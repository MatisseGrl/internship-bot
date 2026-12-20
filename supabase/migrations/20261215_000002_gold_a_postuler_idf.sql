-- gold_a_postuler_idf : la même liste que gold_a_postuler, limitée à Paris / Île-de-France.
-- Vue sur la vue : elle suit automatiquement toute modification de gold_a_postuler.
-- Repérage : lieu ou conditions de la note contiennent un marqueur francilien (liste reprise de
-- travail/v3.py MARQUEURS_IDF, + Châtillon et les numéros de départements), en zone UE.
create or replace view public.gold_a_postuler_idf with (security_invoker = true) as
select
  row_number() over (order by g.position) as position,
  g.liste, g.entreprise, g.titre, g.lieu, g.interet, g.competences, g.realisme,
  g.manque, g.etiquettes, g.conditions, g.url, g.cle
from public.gold_a_postuler g
join public.silver_notation n on n.cle = g.cle
where n.zone = 'ue'
  and (coalesce(g.lieu, '') || ' ' || coalesce(g.conditions, '')) ~* (
    'paris|île-de-france|ile-de-france|plessis|levallois|élancourt|elancourt|vélizy|velizy|rungis|'
    'gennevilliers|meudon|limours|arcueil|boulogne|courbevoie|la défense|la defense|issy|saclay|'
    'palaiseau|massy|guyancourt|montigny|versailles|nanterre|clichy|colombes|saint-denis|montrouge|'
    'malakoff|bagneux|rueil|suresnes|puteaux|vitry|ivry|gif-sur-yvette|orsay|asnières|cergy|évry|evry|'
    'châtillon|chatillon|yvelines|hauts-de-seine|essonne|val-de-marne|val-d''oise|seine-saint-denis|'
    'seine-et-marne|\((75|77|78|91|92|93|94|95)\)'
  );

revoke all on public.gold_a_postuler_idf from anon, authenticated;
