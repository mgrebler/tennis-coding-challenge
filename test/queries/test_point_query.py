from unittest import TestCase

from tennis_calculator.queries.point_query import query_points
from tennis_calculator.results.results import SetResult, MatchResult, NamedMatchResult, GameResult


class TestPointQuery(TestCase):

    def test_prints_points_for_player(self):

        game_results_1_a = [ GameResult(0,4,2) ] * 6
        game_results_1_b = [ GameResult(0,4,2)] + [ GameResult(1,1,4) ] * 6
        game_results_1_c = [ GameResult(1,1,4) ] * 2 + [ GameResult(0,4,2)] * 6

        set_results_1 = [
            SetResult(0, 6, 0, game_results_1_a),
            SetResult(1, 1, 6, game_results_1_b),
            SetResult(0, 6, 2, game_results_1_c)]
        match_result_1 = MatchResult(0, 2, 1, set_results_1)

        game_results_2_a = [ GameResult(0,4,0), GameResult(1,0,4), GameResult(None,1,0) ]

        set_results_2 = [ SetResult(None, 1, 1, game_results_2_a)]
        match_result_2 = MatchResult(None, 0, 0, set_results_2)

        p1 = "p1"
        results = { "01": NamedMatchResult("01", p1, "p2", match_result_1),
                    "02": NamedMatchResult("02", p1, "p3", match_result_2)}

        expected = "65 62"

        output = query_points(p1, results)

        self.assertEqual(expected, output)

    def test_prints_nothing_when_no_player(self):

        p1 = "p1"
        results = { }

        expected = "0 0"

        output = query_points(p1, results)

        self.assertEqual(expected, output)