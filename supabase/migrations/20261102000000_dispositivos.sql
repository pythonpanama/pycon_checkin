-- Kioscos físicos autorizados a marcar check-in.
-- Solo se guarda el hash SHA-256 (hex) de la clave; la clave real vive en el dispositivo.

create table if not exists public.dispositivos (
    id          text primary key,
    clave_hash  text not null unique,
    descripcion text,
    activo      boolean not null default true,
    creado_en   timestamptz not null default now(),
    ultimo_uso  timestamptz
);

alter table public.dispositivos enable row level security;
-- Sin políticas: solo la service_role (Edge Function) puede leerla.

-- Ejemplo de alta (genera la clave fuera de la base y guarda solo el hash):
--   openssl rand -hex 32                      -> clave para config.py
--   echo -n '<clave>' | shasum -a 256         -> hash
--   insert into dispositivos (id, clave_hash, descripcion)
--   values ('kiosco-01', '<hash>', 'Puerta principal');
