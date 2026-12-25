"""Adaptateur Mali du Public Policy Lab (contrat `Country` d'openfisca-policy-app).

Le cœur commun aux pays TaxeIneq (`TaxeIneqCountry`, conventions de réplication, reclassements) reste dans
openfisca-ceq-afrique-ouest ; ce module ne porte que les choix propres au pays. Déplacé d'
`openfisca_ceq_afrique_ouest.app` le 16/12/2026 (un dépôt par pays), sans changement de contenu.
"""

from __future__ import annotations

from openfisca_ceq_afrique_ouest.app import (
    TAX_PARAMETERS,
    ConventionalFallback,
    PopulationAdjustment,
    PopulationExclusion,
    TaxeIneqCountry,
    _catalog,
)
from openfisca_policy_app.engine import ParameterSection


class Mali(TaxeIneqCountry):
    code = "ml"
    legislation_country = "mali"
    iso = "MLI"
    catalog = _catalog("Mali", "Mali")
    parameter_sections = TaxeIneqCountry.parameter_sections + (
        ParameterSection("section.income_tax", (
            "prelevements_obligatoires.impots_directs.impot_traitement_salaire",)),
    )
    # Valeurs retenues le 13/12/2026, conventionnelles : en 2011, TVA à 18 % sans taux réduit
    # obligatoire (OMC WT/TPR/S/236, § 70) ; TEC UEMOA à 4 bandes, sans bande à 35 % (§ 61).
    # Même repli que celui du scénario d'étude du cœur (replis.BIENS_SPECIFIQUES_AVANT_2015, décision du 25/12/2026,
    # afrique-ouest #46) ; l'application n'applique que celui-ci, avec la source propre au pays.
    conventional_fallbacks = (
        ConventionalFallback(
            f"{TAX_PARAMETERS}.tva.taux_reduit", f"{TAX_PARAMETERS}.tva.taux_normal",
            "Taux réduit de 5 % en vigueur au 2012-01-01 (loi n° 2011-078) ; avant : taux normal "
            "(OMC WT/TPR/S/236, § 70). Exonération éventuelle des ordinateurs non vérifiée."),
        ConventionalFallback(
            f"{TAX_PARAMETERS}.droits_douane.biens_specifiques",
            f"{TAX_PARAMETERS}.droits_douane.consommation_finale",
            "Bande à 35 % du TEC CEDEAO au 2015-01-01 ; avant : TEC UEMOA à 4 bandes, plafond 20 % "
            "(OMC WT/TPR/S/236, § 61). Classement SH des produits non vérifié."),
    )
    # Diagnostic du 13/12/2026 sur les fichiers bruts INSTAT (EMOP 2011, passages 1 à 4) et le
    # questionnaire du passage 3 ; règle de désignation décidée le 13/12/2026 (conventionnelle).
    population_adjustments = (
        PopulationAdjustment(
            households=148, persons=1_853, weight_share=0.0233,
            rule="Personne de référence désignée parmi les présents : le conjoint de l'ancien chef "
                 "le plus âgé (110 ménages), à défaut le membre le plus âgé (38) ; à égalité, le "
                 "plus petit identifiant. Les autres liens restent codés par rapport à l'ancien chef.",
            reason="Ménages sans personne de référence : aucun membre 01 ni lien « chef » dans le "
                   "fichier de personnes.",
            origin="Fichier brut INSTAT EMOP 2011, passage 3 (Base_Individu_Definitif_P3.dta) : il "
                   "ne garde que les membres présents (M12 = 4) ; un chef décédé, absent ou parti est "
                   "supprimé sans nouvelle personne de référence, et TaxeIneq (2b-gen-inc-data.do) "
                   "reprend le fichier tel quel. Au passage 4, 100 des 145 chefs retrouvés ont "
                   "M12 différent de 4 (décédés 40, partis 32, absents 28), contre 3 % des autres "
                   "chefs ; 45 sont notés présents (cause non expliquée pour eux). Les chefs "
                   "répartis entre plusieurs logements (inscrits là où ils ont dormi) ne sont pas "
                   "surreprésentés (situation de famille comparable à celle des autres chefs). "
                   "Question posée à l'INSTAT.",
            limit="Les revenus de l'ancien chef ne sont pas dans le fichier et ne sont pas imputés : "
                  "les revenus de ces ménages sont ceux des présents au passage 3. Personnes "
                  "désignées : 130 femmes, 18 hommes, âge médian 40 ans, 5 mineurs (de 2 à 17 ans, "
                  "ménages de 1 à 5 personnes)."),
    )
    population_exclusions = (
        PopulationExclusion(
            households=0, persons=23, weight_share=0.0003,
            reason="Personnes au lien de parenté manquant (9 ménages, qui gardent leurs autres "
                   "membres).",
            origin="Fichier TaxeIneq (cov_i_lien_cm manquant) ; non remonté au fichier brut.",
            limit="Somme des poids des personnes 16 037 438,6 contre 16 042 084 (-0,03 %)."),
    )


COUNTRY = Mali()
