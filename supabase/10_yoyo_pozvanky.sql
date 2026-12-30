-- YOYO: pozvánky do editoru, došlé návrhy, darovaná yoya a přehled hráčů. Jen přidává nové tabulky a funkce, nic stávajícího nemění ani nemaže.
-- Přístup tvůrkyně: účet s právem tvurce, nebo jakýkoliv účet, na kterém někdo zadal kód přehledu. V databázi je jen otisk kódu (bcrypt).
create table if not exists public.yoyo_pozvanky (
  id uuid primary key default gen_random_uuid(),
  kod text unique not null,
  pro text not null default '' check (length(pro) <= 30),
  pocet smallint not null check (pocet between 1 and 50),
  hrac uuid references public.yoyo_hraci(id) on delete cascade,
  zrusena boolean not null default false,
  vytvorena timestamptz not null default now(),
  prijata timestamptz
);
create index if not exists yoyo_pozvanky_hrac on public.yoyo_pozvanky (hrac);
create table if not exists public.yoyo_dosle (
  id text primary key check (id ~ '^n_[a-z0-9]{6,20}$'),
  hrac uuid references public.yoyo_hraci(id) on delete set null,
  jmeno text not null,
  data jsonb not null,
  stav smallint not null default 0 check (stav in (0, 1, 2, 3)),   -- 0 čeká, 1 vráceno k úpravě, 2 zamítnuto, 3 vydáno
  vzkaz text not null default '' check (length(vzkaz) <= 300),
  poslano timestamptz not null default now(),
  zmena timestamptz not null default now()
);
create index if not exists yoyo_dosle_hrac on public.yoyo_dosle (hrac);
create table if not exists public.yoyo_dary (
  hrac uuid not null references public.yoyo_hraci(id) on delete cascade,
  navrh text not null references public.yoyo_navrhy(id) on delete cascade,
  vytvoreno timestamptz not null default now(),
  primary key (hrac, navrh)
);
create index if not exists yoyo_dary_navrh on public.yoyo_dary (navrh);
create table if not exists public.yoyo_kod (jeden boolean primary key default true check (jeden), otisk text not null, zmena timestamptz not null default now());
create table if not exists public.yoyo_spravci (hrac uuid primary key references public.yoyo_hraci(id) on delete cascade, od timestamptz not null default now());
create table if not exists public.yoyo_kod_pokusy (id bigint generated always as identity primary key, hrac uuid not null references public.yoyo_hraci(id) on delete cascade, kdy timestamptz not null default now());
create index if not exists yoyo_kod_pokusy_hrac on public.yoyo_kod_pokusy (hrac, kdy);

alter table public.yoyo_pozvanky enable row level security;
alter table public.yoyo_dosle enable row level security;
alter table public.yoyo_dary enable row level security;
alter table public.yoyo_kod enable row level security;
alter table public.yoyo_spravci enable row level security;
alter table public.yoyo_kod_pokusy enable row level security;
revoke all on public.yoyo_pozvanky, public.yoyo_dosle, public.yoyo_dary, public.yoyo_kod, public.yoyo_spravci, public.yoyo_kod_pokusy from public, anon, authenticated, service_role;

-- pomocné, zvenku se volat nedají
create or replace function public.yoyo_m_sprava(h uuid) returns boolean language sql stable security definer set search_path to '' as $$
  select coalesce((select tvurce from public.yoyo_hraci where id = h), false) or exists (select 1 from public.yoyo_spravci where hrac = h)
$$;
create or replace function public.yoyo_m_cistykod(p text) returns text language sql immutable set search_path to '' as $$
  select regexp_replace(lower(coalesce(p, '')), '[^a-z0-9]', '', 'g')
$$;
create or replace function public.yoyo_m_navrh(p_id text, p_data jsonb) returns boolean language sql immutable set search_path to '' as $$
  select coalesce(p_id, '') ~ '^n_[a-z0-9]{6,20}$' and coalesce(jsonb_typeof(p_data) = 'object', false) and octet_length(coalesce(p_data, '{}'::jsonb)::text) <= 80000
    and not coalesce(p_data ?| array['typ', 'id', 'vy'], true)   -- jen nové yoyo: žádný provázek, úprava původního ani nastavení hry
$$;

-- ===== kód přehledu =====
create or replace function public.yoyo_kod_nastav(p_token text, p_kod text) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); k text := public.yoyo_m_cistykod(p_kod);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select tvurce from public.yoyo_hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  if length(k) not between 10 and 40 then return '{"chyba":"KRATKY"}'; end if;
  insert into public.yoyo_kod (jeden, otisk) values (true, extensions.crypt(k, extensions.gen_salt('bf', 10))) on conflict (jeden) do update set otisk = excluded.otisk, zmena = now();
  delete from public.yoyo_spravci where hrac is not null;   -- nový kód = všechny dosavadní přístupy přes starý kód končí
  insert into public.yoyo_spravci (hrac) values (h);
  return '{"ok":true}';
end $$;
create or replace function public.yoyo_kod_zadej(p_token text, p_kod text) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); k text := public.yoyo_m_cistykod(p_kod); o text;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if length(k) not between 10 and 40 then return '{"chyba":"KOD"}'; end if;
  perform pg_advisory_xact_lock(hashtext('yoyo_kod_zadej'));
  delete from public.yoyo_kod_pokusy where kdy < now() - interval '1 day';
  if (select count(*) from public.yoyo_kod_pokusy where hrac = h and kdy > now() - interval '15 minutes') >= 5
    or (select count(*) from public.yoyo_kod_pokusy where kdy > now() - interval '1 hour') >= 60 then return '{"chyba":"POKUSY"}'; end if;
  select otisk into o from public.yoyo_kod;
  if o is null or extensions.crypt(k, o) is distinct from o then
    insert into public.yoyo_kod_pokusy (hrac) values (h);
    return '{"chyba":"KOD"}';
  end if;
  delete from public.yoyo_kod_pokusy where hrac = h;
  insert into public.yoyo_spravci (hrac) values (h) on conflict (hrac) do nothing;
  return '{"ok":true}';
end $$;
create or replace function public.yoyo_prehled(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not exists (select 1 from public.yoyo_spravci where hrac = h) then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('hraci', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'jmeno', jmeno, 'od', vytvoren, 'naposled', naposled, 'ja', id = h,
    'p', jsonb_build_object('own', yoyo->'own', 'str', yoyo->'str', 'coins', yoyo->'coins', 'eq', yoyo->'eq', 'es', yoyo->'es', 'sk', yoyo->'sk', 'ar', yoyo->'ar', 'pk', yoyo->'pk')) order by naposled desc nulls last), '[]'::jsonb)
    from (select * from public.yoyo_hraci order by naposled desc nulls last limit 500) q), 'celkem', (select count(*) from public.yoyo_hraci));
end $$;

-- ===== pozvánky (tvůrkyně) =====
create or replace function public.yoyo_pozv_nova(p_token text, p_pro text, p_pocet int) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); z constant text := 'abcdefghjkmnpqrstuvwxyz23456789'; b bytea := extensions.gen_random_bytes(40); k text := 'yoyo'; i int;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not public.yoyo_m_sprava(h) then return '{"chyba":"NESMI"}'; end if;
  if p_pocet is null or p_pocet not between 1 and 50 then return '{"chyba":"DATA"}'; end if;
  if (select count(*) from public.yoyo_pozvanky) >= 500 then return '{"chyba":"MOC"}'; end if;
  for i in 0..39 loop exit when length(k) = 14; if get_byte(b, i) < 248 then k := k || substr(z, get_byte(b, i) % 31 + 1, 1); end if; end loop;
  if length(k) <> 14 then return '{"chyba":"MOC"}'; end if;
  insert into public.yoyo_pozvanky (kod, pro, pocet) values (k, left(btrim(regexp_replace(coalesce(p_pro, ''), '[<>&"''[:cntrl:]]', '', 'g')), 30), p_pocet);
  return jsonb_build_object('kod', k);
end $$;
create or replace function public.yoyo_pozv_zmen(p_token text, p_id uuid, p_pocet int, p_zrusena boolean) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not public.yoyo_m_sprava(h) then return '{"chyba":"NESMI"}'; end if;
  if p_pocet is null or p_pocet not between 1 and 50 or p_zrusena is null then return '{"chyba":"DATA"}'; end if;
  update public.yoyo_pozvanky set pocet = p_pocet, zrusena = p_zrusena where id = p_id;
  if not found then return '{"chyba":"DATA"}'; end if;
  return '{"ok":true}';
end $$;
create or replace function public.yoyo_dilna(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not public.yoyo_m_sprava(h) then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object(
    'pozvanky', (select coalesce(jsonb_agg(jsonb_build_object('id', p.id, 'kod', case when p.hrac is null then p.kod end, 'pro', p.pro, 'pocet', p.pocet, 'zrusena', p.zrusena, 'hrac', y.jmeno,
      'poslal', (select count(*) from public.yoyo_dosle d where d.hrac = p.hrac)) order by p.vytvorena desc), '[]'::jsonb) from public.yoyo_pozvanky p left join public.yoyo_hraci y on y.id = p.hrac),
    'dosle', (select coalesce(jsonb_agg(jsonb_build_object('id', d.id, 'jmeno', d.jmeno, 'hrac', d.hrac, 'data', d.data, 'stav', d.stav, 'vzkaz', d.vzkaz, 'poslano', d.poslano) order by (d.stav <> 0), d.zmena desc), '[]'::jsonb) from public.yoyo_dosle d),
    'hraci', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'jmeno', jmeno) order by klic), '[]'::jsonb) from public.yoyo_hraci),
    'dary', (select coalesce(jsonb_agg(jsonb_build_object('h', hrac, 'n', navrh)), '[]'::jsonb) from public.yoyo_dary),
    'kod', exists (select 1 from public.yoyo_kod), 'prehled', exists (select 1 from public.yoyo_spravci where hrac = h),
    'tvurce', (select tvurce from public.yoyo_hraci where id = h));
end $$;
create or replace function public.yoyo_dosly_rozhodni(p_token text, p_id text, p_co text, p_vzkaz text, p_data jsonb) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); d public.yoyo_dosle; t uuid; v text := left(btrim(regexp_replace(coalesce(p_vzkaz, ''), '[<>[:cntrl:]]', '', 'g')), 300); x jsonb;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not public.yoyo_m_sprava(h) then return '{"chyba":"NESMI"}'; end if;
  select * into d from public.yoyo_dosle where id = p_id for update;
  if d.id is null then return '{"chyba":"DATA"}'; end if;
  if d.stav <> 0 then return '{"chyba":"STAV"}'; end if;   -- rozhoduje se jen o tom, co čeká
  if p_data is not null and not public.yoyo_m_navrh(p_id, p_data) then return '{"chyba":"DATA"}'; end if;
  x := coalesce(p_data, d.data) - array['nvr', 'smz'];
  if p_co = 'uloz' then update public.yoyo_dosle set data = x, zmena = now() where id = p_id;
  elsif p_co = 'vrat' then update public.yoyo_dosle set stav = 1, vzkaz = v, zmena = now() where id = p_id;
  elsif p_co = 'zamitni' then update public.yoyo_dosle set stav = 2, vzkaz = v, zmena = now() where id = p_id;
  elsif p_co = 'vydej' then
    select id into t from public.yoyo_hraci where tvurce order by vytvoren limit 1;
    insert into public.yoyo_navrhy (id, autor, data, stav) values (p_id, t, x || jsonb_build_object('jm', 0, 'nvr', d.jmeno), 1) on conflict (id) do nothing;
    if not found then return '{"chyba":"DATA"}'; end if;
    update public.yoyo_dosle set stav = 3, vzkaz = v, data = x, zmena = now() where id = p_id;
  else return '{"chyba":"DATA"}'; end if;
  return '{"ok":true}';
end $$;
create or replace function public.yoyo_daruj(p_token text, p_id text, p_hraci uuid[]) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); n int;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not public.yoyo_m_sprava(h) then return '{"chyba":"NESMI"}'; end if;
  if not exists (select 1 from public.yoyo_dosle where id = p_id and stav = 3) or coalesce(cardinality(p_hraci), 0) not between 1 and 1000 then return '{"chyba":"DATA"}'; end if;
  insert into public.yoyo_dary (hrac, navrh) select y.id, p_id from public.yoyo_hraci y where y.id = any(p_hraci) and exists (select 1 from public.yoyo_navrhy where id = p_id) on conflict do nothing;
  get diagnostics n = row_count;
  return jsonb_build_object('ok', true, 'novych', n);
end $$;

-- ===== pozvaný hráč =====
create or replace function public.yoyo_moje_dilna(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  return jsonb_build_object('pocet', (select coalesce(sum(pocet), 0) from public.yoyo_pozvanky where hrac = h and not zrusena),
    'navrhy', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'data', data, 'stav', stav, 'vzkaz', vzkaz) order by poslano), '[]'::jsonb) from public.yoyo_dosle where hrac = h),
    'dary', (select coalesce(jsonb_agg(navrh), '[]'::jsonb) from public.yoyo_dary where hrac = h),
    'prehled', exists (select 1 from public.yoyo_spravci where hrac = h));
end $$;
create or replace function public.yoyo_pozv_prijmi(p_token text, p_kod text) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  update public.yoyo_pozvanky set hrac = h, prijata = now() where kod = public.yoyo_m_cistykod(p_kod) and hrac is null and not zrusena;
  if not found then return '{"chyba":"KOD"}'; end if;
  return '{"ok":true}';
end $$;
create or replace function public.yoyo_posli_navrh(p_token text, p_id text, p_data jsonb) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); j text; l int; d public.yoyo_dosle;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  select jmeno into j from public.yoyo_hraci where id = h for update;   -- zámek: dvě poslání najednou neobejdou počet
  select coalesce(sum(pocet), 0) into l from public.yoyo_pozvanky where hrac = h and not zrusena;
  if l = 0 then return '{"chyba":"NESMI"}'; end if;
  if not public.yoyo_m_navrh(p_id, p_data) or btrim(coalesce(p_data->>'n', '')) = '' then return '{"chyba":"DATA"}'; end if;
  select * into d from public.yoyo_dosle where id = p_id for update;
  if d.id is not null then
    if d.hrac is distinct from h then return '{"chyba":"DATA"}'; end if;
    if d.stav <> 1 then return '{"chyba":"STAV"}'; end if;   -- znovu jde poslat jen vrácené
    update public.yoyo_dosle set data = p_data - array['nvr', 'smz'], stav = 0, jmeno = j, zmena = now() where id = p_id;
    return '{"ok":true}';
  end if;
  if exists (select 1 from public.yoyo_navrhy where id = p_id) then return '{"chyba":"DATA"}'; end if;
  if (select count(*) from public.yoyo_dosle where hrac = h) >= l then return '{"chyba":"PLNO"}'; end if;
  insert into public.yoyo_dosle (id, hrac, jmeno, data) values (p_id, h, j, p_data - array['nvr', 'smz']) on conflict (id) do nothing;
  if not found then return '{"chyba":"DATA"}'; end if;
  return '{"ok":true}';
end $$;

revoke all on function public.yoyo_m_sprava(uuid), public.yoyo_m_cistykod(text), public.yoyo_m_navrh(text, jsonb), public.yoyo_kod_nastav(text, text), public.yoyo_kod_zadej(text, text), public.yoyo_prehled(text), public.yoyo_pozv_nova(text, text, int),
  public.yoyo_pozv_zmen(text, uuid, int, boolean), public.yoyo_dilna(text), public.yoyo_dosly_rozhodni(text, text, text, text, jsonb), public.yoyo_daruj(text, text, uuid[]), public.yoyo_moje_dilna(text), public.yoyo_pozv_prijmi(text, text), public.yoyo_posli_navrh(text, text, jsonb)
  from public, anon, authenticated, service_role;
grant execute on function public.yoyo_kod_nastav(text, text), public.yoyo_kod_zadej(text, text), public.yoyo_prehled(text), public.yoyo_pozv_nova(text, text, int), public.yoyo_pozv_zmen(text, uuid, int, boolean), public.yoyo_dilna(text),
  public.yoyo_dosly_rozhodni(text, text, text, text, jsonb), public.yoyo_daruj(text, text, uuid[]), public.yoyo_moje_dilna(text), public.yoyo_pozv_prijmi(text, text), public.yoyo_posli_navrh(text, text, jsonb) to anon;
notify pgrst, 'reload schema';
