-- Le Gold prend uniquement les offres du relevé actif du premier filtre.
-- Les notes historiques restent consultables en Silver.
create or replace view public.gold_offres_filtre2 with (security_invoker = true) as
select
  row_number() over (order by n.liste = 'accessible' desc, n.realisme desc, n.competences desc,
                     n.interet desc, n.entreprise, n.titre) as position,
  n.liste, n.entreprise, n.titre, n.lieu, n.interet, n.competences, n.realisme,
  n.manque, n.etiquettes, n.conditions, n.url, n.cle,
  exists (select 1 from public.suivi_candidatures c where c.cle_offre = n.cle) as deja_postulee
from public.silver_notation n
where n.liste is not null
  and exists (
    select 1 from public.silver_offres_filtre1 f
    where f.cle = n.cle and f.dans_snapshot
  )
  and not exists (
    select 1 from public.bronze_bot_offres b
    where b.cle = n.cle and b.retiree_le is not null
  );
