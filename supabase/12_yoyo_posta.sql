-- YOYO: dárky od tvůrkyně konkrétním hráčům (yoyo, provázek, stopa, světlo, zrcadlo, diamanty, coiny). Jen přidává jednu tabulku a funkce, nic stávajícího nemění.
-- Posílat smí jen účet, na kterém je zadaný kód přehledu (yoyo_spravci), stejně jako u přehledu hráčů. Hráč vidí a přebírá jen svoje dárky.
create table if not exists public.yoyo_posta (
  id uuid primary key default gen_random_uuid(),
  hrac uuid not null references public.yoyo_hraci(id) on delete cascade,
  druh text not null check (druh in ('y', 's', 'st', 'sv', 'po', 'z', 'c')),   -- z = diamanty, c = coiny
  vec text check (vec ~ '^[a-z0-9_]{2,30}$'),
  kolik int,
  vzkaz text not null default '' check (length(vzkaz) <= 120),
  poslano timestamptz not null default now(),
  prevzato timestamptz,
  check ((druh = 'c' and vec is null and kolik between 1 and 100000 and kolik is not null) or (druh = 'z' and vec is null and kolik between 1 and 5000 and kolik is not null) or (druh not in ('c', 'z') and vec is not null and kolik is null))
);
create index if not exists yoyo_posta_hrac on public.yoyo_posta (hrac, poslano);
create index if not exists yoyo_posta_poslano on public.yoyo_posta (poslano desc);
alter table public.yoyo_posta enable row level security;
revoke all on public.yoyo_posta from public, anon, authenticated, service_role;

-- ===== tvůrkyně =====
create or replace function public.yoyo_posta_posli(p_token text, p_hraci uuid[], p_druh text, p_vec text, p_kolik int, p_vzkaz text) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); n int; v text := left(btrim(regexp_replace(coalesce(p_vzkaz, ''), '[<>&"[:cntrl:]]', '', 'g')), 120);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not exists (select 1 from public.yoyo_spravci where hrac = h) then return '{"chyba":"NESMI"}'; end if;
  if coalesce(cardinality(p_hraci), 0) not between 1 and 500 then return '{"chyba":"DATA"}'; end if;
  if not coalesce(case when p_druh = 'c' then p_vec is null and p_kolik between 1 and 100000
    when p_druh = 'z' then p_vec is null and p_kolik between 1 and 5000
    when p_druh in ('y', 's', 'st', 'sv', 'po') then p_kolik is null and p_vec ~ '^[a-z0-9_]{2,30}$' else false end, false) then return '{"chyba":"DATA"}'; end if;
  insert into public.yoyo_posta (hrac, druh, vec, kolik, vzkaz) select y.id, p_druh, p_vec, p_kolik, v from public.yoyo_hraci y where y.id = any(p_hraci)
    and (p_vec is null or not exists (select 1 from public.yoyo_posta q where q.hrac = y.id and q.druh = p_druh and q.vec = p_vec and q.prevzato is null));   -- stejná věc už na cestě se nezdvojí
  get diagnostics n = row_count;
  return jsonb_build_object('ok', true, 'poslano', n);
end $$;
create or replace function public.yoyo_posta_seznam(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not exists (select 1 from public.yoyo_spravci where hrac = h) then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('posta', (select coalesce(jsonb_agg(jsonb_build_object('id', q.id, 'hrac', q.hrac, 'jmeno', y.jmeno, 'druh', q.druh, 'vec', q.vec, 'kolik', q.kolik, 'vzkaz', q.vzkaz, 'poslano', q.poslano, 'prevzato', q.prevzato) order by q.poslano desc), '[]'::jsonb)
    from (select * from public.yoyo_posta order by poslano desc limit 200) q join public.yoyo_hraci y on y.id = q.hrac));
end $$;
create or replace function public.yoyo_posta_zpet(p_token text, p_id uuid) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not exists (select 1 from public.yoyo_spravci where hrac = h) then return '{"chyba":"NESMI"}'; end if;
  delete from public.yoyo_posta where id = p_id and prevzato is null;   -- převzatý dárek už vzít nejde
  if not found then return '{"chyba":"STAV"}'; end if;
  return '{"ok":true}';
end $$;

-- ===== hráč =====
create or replace function public.yoyo_moje_posta(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  return jsonb_build_object('posta', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'druh', druh, 'vec', vec, 'kolik', kolik, 'vzkaz', vzkaz) order by poslano), '[]'::jsonb)
    from (select * from public.yoyo_posta where hrac = h and prevzato is null order by poslano limit 50) q));
end $$;
create or replace function public.yoyo_posta_prevzato(p_token text, p_id uuid) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  update public.yoyo_posta set prevzato = now() where id = p_id and hrac = h and prevzato is null;
  return '{"ok":true}';
end $$;

revoke all on function public.yoyo_posta_posli(text, uuid[], text, text, int, text), public.yoyo_posta_seznam(text), public.yoyo_posta_zpet(text, uuid), public.yoyo_moje_posta(text), public.yoyo_posta_prevzato(text, uuid) from public, anon, authenticated, service_role;
grant execute on function public.yoyo_posta_posli(text, uuid[], text, text, int, text), public.yoyo_posta_seznam(text), public.yoyo_posta_zpet(text, uuid), public.yoyo_moje_posta(text), public.yoyo_posta_prevzato(text, uuid) to anon;
notify pgrst, 'reload schema';
