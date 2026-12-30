-- YOYO: pozvání hráčů, kteří už účet mají. Editor se jim otevře bez kódu. Jen přidává jednu funkci.
create or replace function public.yoyo_pozv_hracum(p_token text, p_hraci uuid[], p_pocet int) returns jsonb language plpgsql security definer set search_path to '' as $$
declare h uuid := public.yoyo_m_hrac(p_token); n int;
begin
  if h is null then return '{"chyba":"RELACE"}'; end if;
  if not public.yoyo_m_sprava(h) then return '{"chyba":"NESMI"}'; end if;
  if p_pocet is null or p_pocet not between 1 and 50 or coalesce(cardinality(p_hraci), 0) not between 1 and 100 then return '{"chyba":"DATA"}'; end if;
  if (select count(*) from public.yoyo_pozvanky) + cardinality(p_hraci) > 500 then return '{"chyba":"MOC"}'; end if;
  insert into public.yoyo_pozvanky (kod, pocet, hrac, prijata) select 'primo' || encode(extensions.gen_random_bytes(16), 'hex'), p_pocet, y.id, now() from public.yoyo_hraci y where y.id = any(p_hraci);
  get diagnostics n = row_count;
  if n = 0 then return '{"chyba":"DATA"}'; end if;
  return jsonb_build_object('ok', true, 'pozvano', n);
end $$;
revoke all on function public.yoyo_pozv_hracum(text, uuid[], int) from public, anon, authenticated, service_role;
grant execute on function public.yoyo_pozv_hracum(text, uuid[], int) to anon;
notify pgrst, 'reload schema';
