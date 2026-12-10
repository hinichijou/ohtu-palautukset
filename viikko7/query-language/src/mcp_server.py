from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_builder import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]

@mcp.tool()
def team_players(team: str) -> list[str]:
    """
        Return the players who played for the given team during the NHL 2024-25 season.
        The parameter is the three name acronym of the NHL team, for example "EDM" or "COL".
    """
    return [str(player) for player in stats.team(team)]

@mcp.tool()
def query_players(query: str) -> list[str]:
    """
        Return the players matching the query conditions in the NHL 2024-25 season.
        Query language specification:
        - team = XXX: the player plays in team XXX.
        - <attribute> >= <integer>: the player has at least integer of the attribute.
        - <attribute> < <integer>: the player has less than integer of the attribute.
        - Possible attributes: "goals", "assists" and "points"
        - 'and' and 'or' can be used to combine clauses. 'and' is evaluated before 'or'.
        Example query: "team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50"
    """
    matcher = parse(query)
    return [str(player) for player in stats.matches(matcher)]


if __name__ == "__main__":
    mcp.run()