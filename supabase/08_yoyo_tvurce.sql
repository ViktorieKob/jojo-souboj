-- Právo tvůrkyně: smí ukládat yoya z editoru a pouštět je do hry pro všechny. Nic jiného neodemyká.
alter table public.hraci add column if not exists tvurce boolean not null default false;

create or replace function public.yoyo_navrhy_moje(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select zkouska or tvurce from public.hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('navrhy', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'data', data, 'stav', stav) order by zmena), '[]'::jsonb) from public.yoyo_navrhy where autor = h));
end $$;
create or replace function public.yoyo_navrh_uloz(p_token text, p_id text, p_data jsonb, p_stav int) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token); s int;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not coalesce((select zkouska or tvurce from public.hraci where id = h), false) then return '{"chyba":"NESMI"}'; end if;
  if coalesce(p_id, '') !~ '^n_[a-z0-9]{6,20}$' or p_stav is null or p_stav not in (0, 1, 2) or jsonb_typeof(p_data) is distinct from 'object' or octet_length(p_data::text) > 80000 then return '{"chyba":"DATA"}'; end if;
  if (select count(*) from public.yoyo_navrhy where autor = h) >= 500 and not exists (select 1 from public.yoyo_navrhy where id = p_id) then return '{"chyba":"MOC"}'; end if;
  insert into public.yoyo_navrhy as t (id, autor, data, stav) values (p_id, h, p_data, p_stav)
    on conflict (id) do update set data = excluded.data, zmena = now(), stav = case when t.stav > 0 and excluded.stav = 0 then t.stav else excluded.stav end where t.autor = h
    returning stav into s;
  if s is null then return '{"chyba":"NESMI"}'; end if;
  return jsonb_build_object('stav', s);
end $$;
notify pgrst, 'reload schema';
-- komu: update public.hraci set tvurce = true where jmeno = '…';
