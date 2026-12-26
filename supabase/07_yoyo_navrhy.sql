-- Vlastní yoya z editoru. Číst je může každý hráč, ukládat a pouštět do hry jen účet se zkouska = true.
create table if not exists public.yoyo_navrhy (
  id text primary key check (id ~ '^n_[a-z0-9]{6,20}$'),
  autor uuid references public.hraci(id) on delete set null,
  data jsonb not null,
  stav smallint not null default 0 check (stav in (0, 1, 2)),   -- 0 rozdělané, 1 ve hře, 2 stažené z obchodu (kdo ho má, tomu zůstane)
  zmena timestamptz not null default now()
);
alter table public.yoyo_navrhy enable row level security;
revoke all on public.yoyo_navrhy from public, anon, authenticated;

create or replace function public.yoyo_vitrina() returns jsonb language sql stable security definer set search_path to '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', id, 'data', data, 'stav', stav) order by zmena), '[]'::jsonb) from public.yoyo_navrhy where stav > 0
$$;
create or replace function public.yoyo_navrhy_moje(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select zkouska from public.hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('navrhy', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'data', data, 'stav', stav) order by zmena), '[]'::jsonb) from public.yoyo_navrhy where autor = h));
end $$;
create or replace function public.yoyo_navrh_uloz(p_token text, p_id text, p_data jsonb, p_stav int) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token); s int;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select zkouska from public.hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  if coalesce(p_id, '') !~ '^n_[a-z0-9]{6,20}$' or p_stav is null or p_stav not in (0, 1, 2) or jsonb_typeof(p_data) is distinct from 'object' or octet_length(p_data::text) > 80000 then return '{"chyba":"DATA"}'; end if;
  if (select count(*) from public.yoyo_navrhy where autor = h) >= 500 and not exists (select 1 from public.yoyo_navrhy where id = p_id) then return '{"chyba":"MOC"}'; end if;
  insert into public.yoyo_navrhy as t (id, autor, data, stav) values (p_id, h, p_data, p_stav)
    on conflict (id) do update set data = excluded.data, zmena = now(), stav = case when t.stav > 0 and excluded.stav = 0 then t.stav else excluded.stav end where t.autor = h
    returning stav into s;
  if s is null then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('stav', s);
end $$;
create or replace function public.yoyo_navrh_smaz(p_token text, p_id text) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  delete from public.yoyo_navrhy where id = p_id and autor = h and stav = 0;
  return '{"ok":true}';
end $$;
revoke all on function public.yoyo_vitrina(), public.yoyo_navrhy_moje(text), public.yoyo_navrh_uloz(text, text, jsonb, int), public.yoyo_navrh_smaz(text, text) from public, anon, authenticated;
grant execute on function public.yoyo_vitrina(), public.yoyo_navrhy_moje(text), public.yoyo_navrh_uloz(text, text, jsonb, int), public.yoyo_navrh_smaz(text, text) to anon;
notify pgrst, 'reload schema';
