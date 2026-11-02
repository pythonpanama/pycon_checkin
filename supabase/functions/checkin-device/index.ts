// Recibe el token leído por un kiosco y lo marca con checkin_marcar.
// El kiosco se identifica con la cabecera x-device-key; aquí solo se compara su hash.
import { createClient } from "jsr:@supabase/supabase-js@2";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

const db = createClient(
  Deno.env.get("SUPABASE_URL")!,
  Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!,
);

async function sha256(texto: string): Promise<string> {
  const bytes = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(texto));
  return Array.from(new Uint8Array(bytes)).map((b) => b.toString(16).padStart(2, "0")).join("");
}

function json(cuerpo: unknown, status = 200): Response {
  return new Response(JSON.stringify(cuerpo), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "metodo" }, 405);

  const clave = req.headers.get("x-device-key") ?? "";
  if (clave.length < 32) return json({ error: "no_autorizado" }, 401);

  const { data: dispositivo } = await db
    .from("dispositivos")
    .select("id")
    .eq("clave_hash", await sha256(clave))
    .eq("activo", true)
    .maybeSingle();
  if (!dispositivo) return json({ error: "no_autorizado" }, 401);

  let token = "";
  try {
    token = String((await req.json()).token ?? "").toLowerCase();
  } catch { /* cuerpo inválido: se trata como QR no válido */ }
  if (!UUID.test(token)) return json({ estado: "no_valido" });

  const { data, error } = await db.rpc("checkin_marcar", {
    p_token: token,
    p_metodo: `dispositivo:${dispositivo.id}`,
  });
  if (error) return json({ error: "servidor" }, 502);

  await db.from("dispositivos").update({ ultimo_uso: new Date().toISOString() }).eq("id", dispositivo.id);

  // Solo lo que el kiosco necesita mostrar.
  return json({ estado: data.estado, nombre: data.nombre ?? null, hora: data.hora ?? null });
});
