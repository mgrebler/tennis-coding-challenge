import re


def get_player_name_for_points(query_string):
    m = re.match("Points Player (?P<player_name>.*$)", query_string)
    if m:
        return m.group('player_name')


def query_points(player_name, results):
    games_for = 0
    games_against = 0

    for _, named_match_result in results.iteritems():

        match_result = named_match_result.match_result

        if not _is_player_in_match(named_match_result, player_name):
            continue

        a, b = _get_games_from_set(match_result.set_results)
        if named_match_result.person_1_name == player_name:
            a, b = b, a

        games_for += a
        games_against += b

    return "%s %s" % (games_for, games_against)


def _is_player_in_match(match_result, player_name):
    return match_result.person_0_name == player_name or match_result.person_1_name == player_name


def _get_games_from_set(set_results):
    a, b = 0, 0
    for set in set_results:
        x, y = _get_points_from_games(set)
        a += x
        b += y

    return a, b


def _get_points_from_games(set):
    a, b = 0, 0
    for game in set.game_results:
        a += game.person_0_score
        b += game.person_1_score

    return a, b

