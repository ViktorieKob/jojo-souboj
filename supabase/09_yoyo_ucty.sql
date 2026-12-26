-- Účty YOYO: vlastní tabulky a vlastní přihlášení, nic společného s Mourkem ani psí hrou.
-- Stejná přezdívka může být v obou hrách a jsou to dva různí lidé.
create table if not exists public.yoyo_hraci (
  id uuid primary key default gen_random_uuid(),
  jmeno text not null check (char_length(jmeno) between 3 and 20),
  klic text not null unique,                 -- přezdívka malými písmeny
  heslo text,                                -- jen otisk (bcrypt), účet s Face ID ho nemá
  kod text,                                  -- jen otisk záchranného kódu
  yoyo jsonb,
  yoyo_verze bigint not null default 0,
  tvurce boolean not null default false,     -- smí pouštět yoya z editoru do hry pro všechny
  chyb int not null default 0,
  zamek timestamptz,
  vytvoren timestamptz not null default now(),
  naposled timestamptz not null default now()
);
create table if not exists public.yoyo_relace (
  otisk text primary key,
  hrac uuid not null references public.yoyo_hraci(id) on delete cascade,
  vyprsi timestamptz not null
);
create index if not exists yoyo_relace_hrac on public.yoyo_relace(hrac);
create table if not exists public.yoyo_klice (
  klic text primary key,
  hrac uuid not null references public.yoyo_hraci(id) on delete cascade,
  verejny text not null,
  pocitadlo bigint not null default 0,
  vytvoren timestamptz not null default now()
);
create index if not exists yoyo_klice_hrac on public.yoyo_klice(hrac);
create table if not exists public.yoyo_vyzvy (
  vyzva text primary key,
  typ text not null check (typ in ('novy', 'pridat', 'prihl')),
  hrac uuid,
  jmeno text,
  vyprsi timestamptz not null
);
alter table public.yoyo_hraci enable row level security;
alter table public.yoyo_relace enable row level security;
alter table public.yoyo_klice enable row level security;
alter table public.yoyo_vyzvy enable row level security;
revoke all on public.yoyo_hraci, public.yoyo_relace, public.yoyo_klice, public.yoyo_vyzvy from public, anon, authenticated, service_role;

-- Účty založené v YOYO (nikdy se s nimi nehrál Mourek ani psi) se přenesou i s heslem, klíčem a přihlášením.
insert into public.yoyo_hraci (id, jmeno, klic, heslo, kod, yoyo, yoyo_verze, tvurce, vytvoren, naposled)
  select id, jmeno, klic, heslo, kod, yoyo, yoyo_verze, tvurce, vytvoren, naposled from public.hraci
  where yoyo is not null and postup is null and psi is null on conflict do nothing;
insert into public.yoyo_relace (otisk, hrac, vyprsi) select r.otisk, r.hrac, r.vyprsi from public.relace r join public.yoyo_hraci y on y.id = r.hrac on conflict do nothing;
insert into public.yoyo_klice (klic, hrac, verejny, pocitadlo, vytvoren) select k.klic, k.hrac, k.verejny, k.pocitadlo, k.vytvoren from public.klice k join public.yoyo_hraci y on y.id = k.hrac on conflict do nothing;

alter table public.yoyo_navrhy drop constraint if exists yoyo_navrhy_autor_fkey;
alter table public.yoyo_navrhy add constraint yoyo_navrhy_autor_fkey foreign key (autor) references public.yoyo_hraci(id) on delete set null;

create or replace function public.yoyo_m_jmeno(p text) returns text language sql immutable set search_path = '' as $$
  select case when char_length(j) between 3 and 20 and j ~ '^[[:alnum:]áčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ _.-]+$' then j end
  from (select regexp_replace(btrim(coalesce(p, '')), '\s+', ' ', 'g') j) x
$$;
create or replace function public.yoyo_m_kotisk(p text) returns text language sql immutable set search_path = '' as $$
  select encode(extensions.digest(regexp_replace(upper(coalesce(p, '')), '[^A-Z0-9]', '', 'g'), 'sha256'), 'hex')
$$;
create or replace function public.yoyo_m_token(h uuid) returns text language plpgsql security definer set search_path = '' as $$
declare t text := encode(extensions.gen_random_bytes(32), 'hex');
begin
  delete from public.yoyo_relace where vyprsi < now();
  insert into public.yoyo_relace values (encode(extensions.digest(t, 'sha256'), 'hex'), h, now() + interval '400 days');
  delete from public.yoyo_relace r where r.hrac = h and r.otisk not in (select otisk from public.yoyo_relace where hrac = h order by vyprsi desc limit 10);
  return t;
end $$;
create or replace function public.yoyo_m_hrac(p_token text) returns uuid language sql stable security definer set search_path = '' as $$
  select hrac from public.yoyo_relace where otisk = encode(extensions.digest(coalesce(p_token, ''), 'sha256'), 'hex') and vyprsi > now()
$$;
create or replace function public.yoyo_m_kod(h uuid) returns text language plpgsql security definer set search_path = '' as $$
declare b bytea := extensions.gen_random_bytes(12); k text := '';
begin
  for i in 0..11 loop
    k := k || substr('ABCDEFGHJKLMNPQRSTUVWXYZ23456789', (get_byte(b, i) & 31) + 1, 1) || case when i in (3, 7) then '-' else '' end;
  end loop;
  update public.yoyo_hraci set kod = public.yoyo_m_kotisk(k) where id = h;
  return k;
end $$;
create or replace function public.yoyo_m_plno() returns boolean language sql stable security definer set search_path = '' as $$
  select count(*) >= 200 from public.yoyo_hraci where vytvoren > now() - interval '1 hour'
$$;
create or replace function public.yoyo_registrace(p_jmeno text, p_heslo text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare j text := public.yoyo_m_jmeno(p_jmeno); h uuid;
begin
  if j is null then return '{"chyba":"JMENO"}'; end if;
  if char_length(coalesce(p_heslo, '')) < 8 or octet_length(p_heslo) > 72 then return '{"chyba":"HESLO"}'; end if;
  if public.yoyo_m_plno() then return '{"chyba":"MOC"}'; end if;
  insert into public.yoyo_hraci (jmeno, klic, heslo) values (j, lower(j), extensions.crypt(p_heslo, extensions.gen_salt('bf', 10))) on conflict (klic) do nothing returning id into h;
  if h is null then return '{"chyba":"OBSAZENO"}'; end if;
  return jsonb_build_object('token', public.yoyo_m_token(h), 'id', h, 'jmeno', j, 'kod', public.yoyo_m_kod(h));
end $$;
create or replace function public.yoyo_prihlaseni(p_jmeno text, p_heslo text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare r public.yoyo_hraci;
begin
  select * into r from public.yoyo_hraci where klic = lower(regexp_replace(btrim(coalesce(p_jmeno, '')), '\s+', ' ', 'g')) for update;
  if r.id is null then return '{"chyba":"NESEDI"}'; end if;
  if r.zamek > now() then return '{"chyba":"POKUSY"}'; end if;
  -- účet jen s Face ID heslo nemá, heslem se do něj nesmí dostat nikdo
  if r.heslo is null or octet_length(coalesce(p_heslo, '')) > 72 or extensions.crypt(coalesce(p_heslo, ''), r.heslo) is distinct from r.heslo then
    update public.yoyo_hraci set chyb = case when chyb >= 9 then 0 else chyb + 1 end, zamek = case when chyb >= 9 then now() + interval '15 minutes' end where id = r.id;
    return '{"chyba":"NESEDI"}';
  end if;
  update public.yoyo_hraci set chyb = 0, zamek = null, naposled = now() where id = r.id;
  return jsonb_build_object('token', public.yoyo_m_token(r.id), 'id', r.id, 'jmeno', r.jmeno);
end $$;
create or replace function public.yoyo_obnova(p_jmeno text, p_kod text, p_heslo text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare r public.yoyo_hraci;
begin
  if char_length(coalesce(p_heslo, '')) < 8 or octet_length(p_heslo) > 72 then return '{"chyba":"HESLO"}'; end if;
  select * into r from public.yoyo_hraci where klic = lower(regexp_replace(btrim(coalesce(p_jmeno, '')), '\s+', ' ', 'g')) for update;
  if r.id is null then return '{"chyba":"KOD"}'; end if;
  if r.zamek > now() then return '{"chyba":"POKUSY"}'; end if;
  if r.kod is null or r.kod is distinct from public.yoyo_m_kotisk(p_kod) then
    update public.yoyo_hraci set chyb = case when chyb >= 9 then 0 else chyb + 1 end, zamek = case when chyb >= 9 then now() + interval '15 minutes' end where id = r.id;
    return '{"chyba":"KOD"}';
  end if;
  delete from public.yoyo_relace where hrac = r.id;
  update public.yoyo_hraci set heslo = extensions.crypt(p_heslo, extensions.gen_salt('bf', 10)), chyb = 0, zamek = null, naposled = now() where id = r.id;
  return jsonb_build_object('token', public.yoyo_m_token(r.id), 'id', r.id, 'jmeno', r.jmeno, 'kod', public.yoyo_m_kod(r.id));
end $$;
create or replace function public.yoyo_odhlaseni(p_token text) returns void language sql security definer set search_path = '' as $$
  delete from public.yoyo_relace where otisk = encode(extensions.digest(coalesce(p_token, ''), 'sha256'), 'hex')
$$;
create or replace function public.yoyo_k_start(p_vyzva text, p_typ text, p_jmeno text, p_token text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare h uuid; j text;
begin
  delete from public.yoyo_vyzvy where vyprsi < now();
  if (select count(*) from public.yoyo_vyzvy) >= 1000 then return '{"chyba":"MOC"}'; end if;
  if p_typ = 'novy' then
    j := public.yoyo_m_jmeno(p_jmeno); h := gen_random_uuid();
    if j is null then return '{"chyba":"JMENO"}'; end if;
    if public.yoyo_m_plno() then return '{"chyba":"MOC"}'; end if;
    if exists (select 1 from public.yoyo_hraci where klic = lower(j)) then return '{"chyba":"OBSAZENO"}'; end if;
  elsif p_typ = 'pridat' then
    h := public.yoyo_m_hrac(p_token);
    if h is null then return '{"chyba":"RELACE"}'; end if;
    if (select count(*) from public.yoyo_klice where hrac = h) >= 10 then return '{"chyba":"KLICU"}'; end if;
    select jmeno into j from public.yoyo_hraci where id = h;
  end if;
  insert into public.yoyo_vyzvy values (p_vyzva, p_typ, h, j, now() + interval '5 minutes');
  return jsonb_build_object('hrac', h, 'jmeno', j, 'klice', (select coalesce(jsonb_agg(klic), '[]') from public.yoyo_klice where hrac = h));
end $$;
create or replace function public.yoyo_k_novy(p_vyzva text, p_klic text, p_verejny text, p_pocitadlo bigint) returns jsonb language plpgsql security definer set search_path = '' as $$
declare v public.yoyo_vyzvy; h uuid;
begin
  delete from public.yoyo_vyzvy where vyzva = p_vyzva and typ = 'novy' and vyprsi > now() returning * into v;
  if v.vyzva is null then return '{"chyba":"VYZVA"}'; end if;
  insert into public.yoyo_hraci (id, jmeno, klic) values (v.hrac, v.jmeno, lower(v.jmeno)) on conflict (klic) do nothing returning id into h;
  if h is null then return '{"chyba":"OBSAZENO"}'; end if;
  insert into public.yoyo_klice (klic, hrac, verejny, pocitadlo) values (p_klic, h, p_verejny, p_pocitadlo);
  return jsonb_build_object('token', public.yoyo_m_token(h), 'id', h, 'jmeno', v.jmeno, 'kod', public.yoyo_m_kod(h));
end $$;
create or replace function public.yoyo_k_pridat(p_vyzva text, p_token text, p_klic text, p_verejny text, p_pocitadlo bigint) returns jsonb language plpgsql security definer set search_path = '' as $$
declare v public.yoyo_vyzvy; h uuid := public.yoyo_m_hrac(p_token);
begin
  delete from public.yoyo_vyzvy where vyzva = p_vyzva and typ = 'pridat' and hrac = h and vyprsi > now() returning * into v;
  if v.vyzva is null then return '{"chyba":"VYZVA"}'; end if;
  insert into public.yoyo_klice (klic, hrac, verejny, pocitadlo) values (p_klic, h, p_verejny, p_pocitadlo);
  return '{"ok":true}';
end $$;
create or replace function public.yoyo_k_najdi(p_klic text) returns jsonb language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('verejny', verejny, 'pocitadlo', pocitadlo, 'hrac', hrac) from public.yoyo_klice where klic = p_klic
$$;
create or replace function public.yoyo_k_prihl(p_vyzva text, p_klic text, p_pocitadlo bigint) returns jsonb language plpgsql security definer set search_path = '' as $$
declare v public.yoyo_vyzvy; r public.yoyo_hraci;
begin
  delete from public.yoyo_vyzvy where vyzva = p_vyzva and typ = 'prihl' and vyprsi > now() returning * into v;
  if v.vyzva is null then return '{"chyba":"VYZVA"}'; end if;
  update public.yoyo_klice set pocitadlo = p_pocitadlo where klic = p_klic;
  update public.yoyo_hraci u set naposled = now() from public.yoyo_klice k where k.klic = p_klic and u.id = k.hrac returning u.* into r;
  if r.id is null then return '{"chyba":"KLIC"}'; end if;
  return jsonb_build_object('token', public.yoyo_m_token(r.id), 'id', r.id, 'jmeno', r.jmeno);
end $$;
create or replace function public.nacti_yoyo(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  return (select jsonb_build_object('postup', yoyo, 'verze', yoyo_verze, 'heslo', heslo is not null, 'klicu', (select count(*) from public.yoyo_klice k where k.hrac = h)) from public.yoyo_hraci where id = h);
end $$;
create or replace function public.uloz_yoyo(p_token text, p_postup jsonb, p_verze bigint) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); v bigint;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if jsonb_typeof(p_postup) is distinct from 'object' or octet_length(p_postup::text) > 100000 then return '{"chyba":"DATA"}'; end if;
  update public.yoyo_hraci u set yoyo = p_postup, yoyo_verze = u.yoyo_verze + 1, naposled = now() where u.id = h and u.yoyo_verze = p_verze returning u.yoyo_verze into v;
  if v is null then return '{"chyba":"KONFLIKT"}'; end if;
  return jsonb_build_object('verze', v);
end $$;
create or replace function public.yoyo_navrhy_moje(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select tvurce from public.yoyo_hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('navrhy', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'data', data, 'stav', stav) order by zmena), '[]'::jsonb) from public.yoyo_navrhy where autor = h));
end $$;
create or replace function public.yoyo_navrh_uloz(p_token text, p_id text, p_data jsonb, p_stav int) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); s int;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select tvurce from public.yoyo_hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  if coalesce(p_id, '') !~ '^n_[a-z0-9]{6,20}$' or p_stav is null or p_stav not in (0, 1, 2) or jsonb_typeof(p_data) is distinct from 'object' or octet_length(p_data::text) > 80000 then return '{"chyba":"DATA"}'; end if;
  if (select count(*) from public.yoyo_navrhy where autor = h) >= 500 and not exists (select 1 from public.yoyo_navrhy where id = p_id) then return '{"chyba":"MOC"}'; end if;
  insert into public.yoyo_navrhy as t (id, autor, data, stav) values (p_id, h, p_data, p_stav)
    on conflict (id) do update set data = excluded.data, zmena = now(), stav = case when t.stav > 0 and excluded.stav = 0 then t.stav else excluded.stav end where t.autor = h
    returning stav into s;
  if s is null then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('stav', s);
end $$;
create or replace function public.yoyo_navrh_smaz(p_token text, p_id text) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  delete from public.yoyo_navrhy where id = p_id and autor = h and stav = 0;
  return '{"ok":true}';
end $$;

revoke all on function public.yoyo_m_jmeno(text), public.yoyo_m_kotisk(text), public.yoyo_m_token(uuid), public.yoyo_m_hrac(text), public.yoyo_m_kod(uuid), public.yoyo_m_plno(), public.yoyo_registrace(text, text), public.yoyo_prihlaseni(text, text), public.yoyo_obnova(text, text, text), public.yoyo_odhlaseni(text), public.yoyo_k_start(text, text, text, text), public.yoyo_k_novy(text, text, text, bigint), public.yoyo_k_pridat(text, text, text, text, bigint), public.yoyo_k_najdi(text), public.yoyo_k_prihl(text, text, bigint), public.nacti_yoyo(text), public.uloz_yoyo(text, jsonb, bigint), public.yoyo_navrhy_moje(text), public.yoyo_navrh_uloz(text, text, jsonb, int), public.yoyo_navrh_smaz(text, text) from public, anon, authenticated, service_role;
grant execute on function public.yoyo_registrace(text, text), public.yoyo_prihlaseni(text, text), public.yoyo_obnova(text, text, text), public.yoyo_odhlaseni(text), public.nacti_yoyo(text), public.uloz_yoyo(text, jsonb, bigint), public.yoyo_navrhy_moje(text), public.yoyo_navrh_uloz(text, text, jsonb, int), public.yoyo_navrh_smaz(text, text) to anon;
grant execute on function public.yoyo_k_start(text, text, text, text), public.yoyo_k_novy(text, text, text, bigint), public.yoyo_k_pridat(text, text, text, text, bigint), public.yoyo_k_najdi(text), public.yoyo_k_prihl(text, text, bigint) to service_role;
notify pgrst, 'reload schema';
