"""Offline tests for OpenAlex venue matching and work conversion."""

import pytest

from src.connectors.openalex_connector import _VENUE_MAP, _map_venue, _work_to_paper


@pytest.mark.parametrize(
    "name",
    [
        "Frontiers in Artificial Intelligence",
        "Engineering Applications of Artificial Intelligence",
        "Applied Artificial Intelligence",
        "Proceedings of Machine Learning Research",
        "Machine Learning: Science and Technology",
        "Pattern Recognition Letters",
        "Workshop on Computer Vision and Pattern Recognition",
    ],
)
def test_unlisted_venue_keeps_its_name_and_has_no_rank(name: str) -> None:
    assert _map_venue({"display_name": name}) == (name, "")


@pytest.mark.parametrize(("name", "expected"), list(_VENUE_MAP.items()))
def test_listed_venue(name: str, expected: tuple[str, str]) -> None:
    assert _map_venue({"display_name": name}) == expected


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("  aRtiFicial inTellIgence  ", ("AIJ", "A*")),
        # OpenAlex source records S4210191458, S4363608991, S4393915740, S4210176548.
        (
            "Proceedings of the AAAI Conference on Artificial Intelligence",
            ("AAAI", "A*"),
        ),
        (
            "Conference on Empirical Methods in Natural Language Processing (EMNLP)",
            ("EMNLP", "A*"),
        ),
        (
            "Proceedings of the conference - Association for Computational "
            "Linguistics. Meeting",
            ("ACL", "A*"),
        ),
        (
            "Annual Meeting of the Association for Computational Linguistics (ACL)",
            ("ACL", "A*"),
        ),
        (
            "IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)",
            ("CVPR", "A*"),
        ),
        (
            "IEEE Computer Society Conference on Computer Vision and Pattern "
            "Recognition/Proceedings - IEEE Computer Society Conference on "
            "Computer Vision and Pattern Recognition/Proceedings",
            ("CVPR", "A*"),
        ),
    ],
)
def test_known_venue_variant(name: str, expected: tuple[str, str]) -> None:
    assert _map_venue({"display_name": name}) == expected


def test_work_conversion_keeps_unranked_journal_and_reconstructs_abstract() -> None:
    work = {
        "id": "https://openalex.org/W123",
        "title": "Example article",
        "type": "article",
        "abstract_inverted_index": {"learn": [1], "models": [0, 2]},
        "primary_location": {
            "source": {
                "display_name": "Frontiers in Artificial Intelligence",
                "type": "journal",
            },
        },
    }

    paper = _work_to_paper(work)

    assert paper is not None
    assert paper.abstract == "models learn models"
    assert paper.source_type == "journal"
    assert paper.venue == "Frontiers in Artificial Intelligence"
    assert paper.conference_rank == ""
