# ai_functions.py

def erstelle_gutachten(roht_text):
    """
    Erstellt ein strukturiertes psychotherapeutisches Gutachten aus einem Rohtext.
    Dummy-Version: Keine echte KI, nur Platzhalter.
    """
    gutachten_template = f"""
1. Anamnese
--------------------
{{Hier Anamnese aus Rohtext extrahieren oder markieren, wenn fehlt}}

2. Psychopathologischer Befund
--------------------
{{Hier Befund aus Rohtext extrahieren oder markieren, wenn fehlt}}

3. Diagnose (mit Begründung)
--------------------
{{Hier Diagnose formulieren, keine Annahmen, Hinweise, wenn unvollständig}}

4. Beurteilung
--------------------
{{Hier Beurteilung basierend auf Befund & Diagnose}}

5. Prognose
--------------------
{{Hier Prognose basierend auf Beurteilung}}

Hinweise:
- Diagnose und Befund logisch zusammenpassen prüfen
- Fehlende Informationen markiert
- Argumentation transparent
"""
    return gutachten_template

def analysiere_gutachten(gutachten_text):
    """
    Dummy-Analyse: Prüft das Gutachten auf Schwächen und gibt Verbesserungsvorschläge.
    """
    schwächen = [
        "Diagnose könnte ausführlicher begründet werden.",
        "Anamnese teilweise unvollständig.",
        "Beurteilung muss mehr auf Befund eingehen."
    ]
    verbesserung = [
        "Klarere Trennung zwischen Anamnese und Befund.",
        "Fehlende Angaben in Diagnose ergänzen.",
        "Argumentationsketten explizit darstellen."
    ]
    return {
        "schwaechen": schwächen,
        "verbesserungsvorschlaege": verbesserung
    }
