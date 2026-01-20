drop view avg_day_and_month;
CREATE VIEW avg_day_and_month AS
SELECT
    Mois,
    Jour,
    AVG(Entree) AS moyenne_jour
FROM data_arcose
GROUP BY Mois, Jour
ORDER BY Mois, moyenne_jour desc;


--Nombre de passages moyen par mois
CREATE view avg_pass as
SELECT Mois,avg(Passage) as average_passages
from data_arcose
group by Mois
order by average_passages desc;

SELECT ae.Mois, ae.average_entries, ap.average_passages
from avg_ent as ae
join avg_pass as ap on ap.Mois = ae.Mois;

select Jour, avg(Entree) as aven, avg(Passage) as avpa
from data_arcose
group by Jour order by aven desc;




