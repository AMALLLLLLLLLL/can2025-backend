import httpx
from datetime import datetime, date
from typing import List, Optional
from src.models.match import Match

async def get_matches(date_filter: Optional[str] = None) -> List[Match]:
    # URL pour récupérer les matchs de la CAN 2025
    url = "http://site.api.espn.com/apis/site/v2/sports/soccer/caf.nations/scoreboard?dates=20251221-20260118&limit=100"
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            response.raise_for_status()
            events = response.json().get("events", [])
        
        matches = []
        today = date.today()
        
        for event in events:
            competition = event["competitions"][0]
            home_team = competition["competitors"][0]["team"]["displayName"]
            away_team = competition["competitors"][1]["team"]["displayName"]
            status = competition["status"]["type"]["state"]
            home_score = competition["competitors"][0].get("score", "0")
            away_score = competition["competitors"][1].get("score", "0")
            score = f"{home_score} - {away_score}" if status == "post" or status == "in" else "TBD"
            
            if status == "in":
                clock = competition["status"].get("displayClock", "N/A")
                period = competition["status"].get("period", "N/A")
                score += f" (Live: {clock}, Period {period})"
            
            stadium = competition.get("venue", {}).get("fullName", "Complexe Sportif Prince Moulay Abdellah")
            
            # Parse la date du match
            match_datetime = datetime.strptime(event["date"], "%Y-%m-%dT%H:%MZ")
            match_date = match_datetime.date()
            
            # Filtrer par date si demandé
            if date_filter == "today":
                if match_date != today:
                    continue
            elif date_filter:
                # Si une date spécifique est fournie
                try:
                    filter_date = datetime.strptime(date_filter, "%Y-%m-%d").date()
                    if match_date != filter_date:
                        continue
                except ValueError:
                    # Si le format de date est invalide, on ignore le filtre
                    pass
            
            matches.append(Match(
                id=event["id"],
                date=match_datetime,
                home_team=home_team,
                away_team=away_team,
                status="Live" if status == "in" else "Upcoming" if status == "pre" else "Completed",
                score=score,
                stadium=stadium
            ))
        
        # Trier les matchs par date
        matches.sort(key=lambda x: x.date)
        return matches
        
    except httpx.RequestException as e:
        raise Exception(f"Erreur lors de la récupération des matchs : {str(e)}")
    except Exception as e:
        raise Exception(f"Erreur inattendue : {str(e)}")