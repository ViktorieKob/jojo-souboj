-- Postup hry YOYO ve stejném účtu jako Mourek a psí hra. Nic z jejich postupu se nemění.
-- Vlož celé do Supabase: SQL Editor, New query, Run. Dá se spustit i víckrát.
alter table public.hraci add column if not exists yoyo jsonb;
alter table public.hraci add column if not exists yoyo_verze bigint not null default 0;

create or replace function public.nacti_yoyo(p_token text) returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token);
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  return (select jsonb_build_object('postup', yoyo, 'verze', yoyo_verze, 'heslo', heslo is not null, 'klicu', (select count(*) from public.klice k where k.hrac = h)) from public.hraci where id = h);
end $$;

create or replace function public.uloz_yoyo(p_token text, p_postup jsonb, p_verze bigint) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.m_hrac(p_token); v bigint;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if jsonb_typeof(p_postup) is distinct from 'object' or octet_length(p_postup::text) > 100000 then return '{"chyba":"DATA"}'; end if;
  update public.hraci u set yoyo = p_postup, yoyo_verze = u.yoyo_verze + 1, naposled = now() where u.id = h and u.yoyo_verze = p_verze returning u.yoyo_verze into v;
  if v is null then return '{"chyba":"KONFLIKT"}'; end if;
  return jsonb_build_object('verze', v);
end $$;

revoke all on function public.nacti_yoyo(text), public.uloz_yoyo(text, jsonb, bigint) from public, anon, authenticated;
grant execute on function public.nacti_yoyo(text), public.uloz_yoyo(text, jsonb, bigint) to anon;
notify pgrst, 'reload schema';
