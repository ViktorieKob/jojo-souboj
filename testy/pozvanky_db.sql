-- Zkouška databáze pozvánek na MÍSTNÍ zkušební databázi, nikdy ne na ostré: 09 a 10 nahrané, pak tenhle soubor
\set ON_ERROR_STOP 1
create temp table t(k text primary key, v text);grant all on t to anon;
create temp table vys(co text, ok boolean);grant all on vys to anon;
create function pg_temp.z(co text, je jsonb, chyba text) returns void language sql as $$insert into vys values(co, je->>'chyba' is not distinct from chyba)$$;
insert into t select 'V',public.yoyo_registrace('Tvurkyne','heslo-zkouska')->>'token';insert into t select 'A',public.yoyo_registrace('Anna','heslo-zkouska')->>'token';insert into t select 'B',public.yoyo_registrace('Borek','heslo-zkouska')->>'token';insert into t select 'N',public.yoyo_registrace('Novy ucet','heslo-zkouska')->>'token';
update public.yoyo_hraci set tvurce=true where jmeno='Tvurkyne';
create function pg_temp.tk(x text) returns text language sql as $$select v from t where k=x$$;
insert into t values('d','{"n":"Kometa","s":"misa","r":5}');
set role anon;
-- cizí účet nesmí nic
select pg_temp.z('cizí nevytvoří pozvánku',public.yoyo_pozv_nova(pg_temp.tk('A'),'x',3),'NESMI'),pg_temp.z('cizí nevidí dílnu',public.yoyo_dilna(pg_temp.tk('A')),'NESMI'),pg_temp.z('cizí nevidí přehled',public.yoyo_prehled(pg_temp.tk('A')),'NESMI'),pg_temp.z('cizí nenastaví kód',public.yoyo_kod_nastav(pg_temp.tk('A'),'tajnykod12345'),'NESMI'),pg_temp.z('bez přihlášení nic',public.yoyo_dilna('x'),'RELACE'),pg_temp.z('bez pozvánky neposlat',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa1',(pg_temp.tk('d'))::jsonb),'NESMI');
-- pozvánka na dvě
insert into t select 'kod',public.yoyo_pozv_nova(pg_temp.tk('V'),'Anička <b>',2)->>'kod';
insert into vys select 'kód má správný tvar',pg_temp.tk('kod')~'^yoyo[a-z2-9]{10}$';
select pg_temp.z('špatný kód',public.yoyo_pozv_prijmi(pg_temp.tk('A'),'yoyoaaaaaaaaaa'),'KOD');
select pg_temp.z('přijme velkými a s pomlčkou',public.yoyo_pozv_prijmi(pg_temp.tk('A'),upper(substr(pg_temp.tk('kod'),1,4)||'-'||substr(pg_temp.tk('kod'),5))),null);
select pg_temp.z('podruhé už ne',public.yoyo_pozv_prijmi(pg_temp.tk('B'),pg_temp.tk('kod')),'KOD');
select pg_temp.z('první',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa1',(pg_temp.tk('d'))::jsonb||'{"nvr":"Lhar","smz":0}'),null);
select pg_temp.z('stejné znovu ne',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa1',(pg_temp.tk('d'))::jsonb),'STAV');
select pg_temp.z('úprava původního yoya ne',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa9','{"typ":"u","id":"start","n":"x"}'),'DATA'),pg_temp.z('beze jména ne',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa9','{"n":" "}'),'DATA'),pg_temp.z('moc velké ne',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa9',jsonb_build_object('n','x','L',repeat('a',90000))),'DATA');
select pg_temp.z('druhé',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa2',(pg_temp.tk('d'))::jsonb),null);
select pg_temp.z('třetí nad počet',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa3',(pg_temp.tk('d'))::jsonb),'PLNO');
select pg_temp.z('hráč nevydá',public.yoyo_dosly_rozhodni(pg_temp.tk('A'),'n_aaaaaa1','vydej','',null),'NESMI'),pg_temp.z('hráč nepustí starou cestou',public.yoyo_navrh_uloz(pg_temp.tk('A'),'n_aaaaaa1',(pg_temp.tk('d'))::jsonb,1),'NESMI'),pg_temp.z('hráč nedaruje',public.yoyo_daruj(pg_temp.tk('A'),'n_aaaaaa1',array[gen_random_uuid()]),'NESMI');
select pg_temp.z('vrátit',public.yoyo_dosly_rozhodni(pg_temp.tk('V'),'n_aaaaaa1','vrat','Zkus jinou barvu',null),null);
insert into vys select 'vzkaz došel',public.yoyo_moje_dilna(pg_temp.tk('A'))->'navrhy'->0->>'vzkaz'='Zkus jinou barvu';
select pg_temp.z('vrácené jde znovu i s plným počtem',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa1',(pg_temp.tk('d'))::jsonb||'{"n":"Kometa 2"}'),null);
select pg_temp.z('zamítnout',public.yoyo_dosly_rozhodni(pg_temp.tk('V'),'n_aaaaaa2','zamitni','',null),null);
select pg_temp.z('zamítnuté nevrátí místo',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa3',(pg_temp.tk('d'))::jsonb),'PLNO');
select pg_temp.z('darovat nevydané ne',public.yoyo_daruj(pg_temp.tk('V'),'n_aaaaaa1',array[gen_random_uuid()]),'DATA');
insert into vys select 'před vydáním není ve hře',public.yoyo_vitrina()='[]';
select pg_temp.z('vydat',public.yoyo_dosly_rozhodni(pg_temp.tk('V'),'n_aaaaaa1','vydej','',(pg_temp.tk('d'))::jsonb||'{"n":"Kometa III"}'),null);
select pg_temp.z('vydat dvakrát ne',public.yoyo_dosly_rozhodni(pg_temp.tk('V'),'n_aaaaaa1','vydej','',null),'STAV');
insert into vys select 've hře se jménem autora',public.yoyo_vitrina()->0->'data'->>'nvr'='Anna' and public.yoyo_vitrina()->0->'data'->>'n'='Kometa III';
insert into vys select 'autor nic nedostal sám',public.yoyo_moje_dilna(pg_temp.tk('A'))->'dary'='[]';
insert into vys select 'dar jen vybranému',(public.yoyo_daruj(pg_temp.tk('V'),'n_aaaaaa1',(select array_agg((x->>'id')::uuid) from jsonb_array_elements(public.yoyo_dilna(pg_temp.tk('V'))->'hraci') x where x->>'jmeno'='Borek'))->>'novych')='1';
insert into vys select 'dar došel jen jemu',public.yoyo_moje_dilna(pg_temp.tk('B'))->'dary'='["n_aaaaaa1"]' and public.yoyo_moje_dilna(pg_temp.tk('A'))->'dary'='[]';
insert into vys select 'cizí nevidí Aniny návrhy',public.yoyo_moje_dilna(pg_temp.tk('B'))->'navrhy'='[]';
select pg_temp.z('zrušit pozvánku',public.yoyo_pozv_zmen(pg_temp.tk('V'),(public.yoyo_dilna(pg_temp.tk('V'))->'pozvanky'->0->>'id')::uuid,9,true),null);
select pg_temp.z('po zrušení neposlat',public.yoyo_posli_navrh(pg_temp.tk('A'),'n_aaaaaa3',(pg_temp.tk('d'))::jsonb),'NESMI');
-- pozvání hráčů s účtem
select pg_temp.z('cizí nepozve přímo',public.yoyo_pozv_hracum(pg_temp.tk('B'),array[gen_random_uuid()],1),'NESMI'),pg_temp.z('neznámého pozvat nejde',public.yoyo_pozv_hracum(pg_temp.tk('V'),array[gen_random_uuid()],1),'DATA'),pg_temp.z('nikoho pozvat nejde',public.yoyo_pozv_hracum(pg_temp.tk('V'),'{}',1),'DATA');
select pg_temp.z('pozvat přímo',public.yoyo_pozv_hracum(pg_temp.tk('V'),(select array_agg((x->>'id')::uuid) from jsonb_array_elements(public.yoyo_dilna(pg_temp.tk('V'))->'hraci') x where x->>'jmeno'='Borek'),1),null);
insert into vys select 'přímo pozvaný má editor bez kódu',public.yoyo_moje_dilna(pg_temp.tk('B'))->>'pocet'='1' and public.yoyo_moje_dilna(pg_temp.tk('N'))->>'pocet'='0';
insert into vys select 'přímá pozvánka neukazuje kód',public.yoyo_dilna(pg_temp.tk('V'))::text !~ 'primo[0-9a-f]';
-- kód přehledu
select pg_temp.z('přehled před kódem ani tvůrkyni',public.yoyo_prehled(pg_temp.tk('V')),'NESMI'),pg_temp.z('krátký kód ne',public.yoyo_kod_nastav(pg_temp.tk('V'),'kratky'),'KRATKY');
select pg_temp.z('nastavit kód',public.yoyo_kod_nastav(pg_temp.tk('V'),'Zkusebni Kod-77 x'),null);
select pg_temp.z('nový účet kódem',public.yoyo_kod_zadej(pg_temp.tk('N'),'zkusebnikod77y'),'KOD');
select pg_temp.z('nový účet kódem dovnitř',public.yoyo_kod_zadej(pg_temp.tk('N'),'zkusebnikod77x'),null);
select pg_temp.z('nový účet vidí přehled',public.yoyo_prehled(pg_temp.tk('N')),null),pg_temp.z('nový účet vidí dílnu',public.yoyo_dilna(pg_temp.tk('N')),null);
insert into vys select 'přehled nevydá hesla',public.yoyo_prehled(pg_temp.tk('N'))::text !~ 'heslo|\$2a|otisk' and jsonb_array_length(public.yoyo_prehled(pg_temp.tk('N'))->'hraci')=4;
select pg_temp.z('špatně '||i,public.yoyo_kod_zadej(pg_temp.tk('B'),'spatnykod000'||i),case when i<=5 then 'KOD' else 'POKUSY' end) from generate_series(1,6) i;
select pg_temp.z('po zamčení ani správný',public.yoyo_kod_zadej(pg_temp.tk('B'),'zkusebnikod77x'),'POKUSY');
select pg_temp.z('změna kódu',public.yoyo_kod_nastav(pg_temp.tk('V'),'uplnejinykod99'),null);
select pg_temp.z('starý přístup skončil',public.yoyo_prehled(pg_temp.tk('N')),'NESMI'),pg_temp.z('tvůrkyni zůstal',public.yoyo_prehled(pg_temp.tk('V')),null);
do $$declare q text;begin foreach q in array array['yoyo_pozvanky','yoyo_dosle','yoyo_dary','yoyo_kod','yoyo_spravci','yoyo_kod_pokusy'] loop begin execute 'select 1 from public.'||q;insert into vys values('tabulka '||q||' zavřená',false);exception when insufficient_privilege then insert into vys values('tabulka '||q||' zavřená',true);end;end loop;
begin perform public.yoyo_m_sprava(gen_random_uuid());insert into vys values('pomocná zavřená',false);exception when insufficient_privilege then insert into vys values('pomocná zavřená',true);end;end$$;
reset role;
select case when ok then 'ok   ' else 'CHYBA' end||' '||co from vys order by ok desc;select 'CHYB '||count(*) filter(where ok is not true)||' z '||count(*) from vys;
