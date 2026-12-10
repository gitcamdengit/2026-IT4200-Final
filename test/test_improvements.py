import pytest

from app import find_by_id, total_stats


def test_status_endpoint(client):
    response = client.get("/status")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_bug_endpoint(client):
    response = client.get("/pokemon/bug")
    assert response.status_code == 200

    data = response.get_json()
    assert data["count"] == 8
    assert len(data["pokemon"]) == data["count"]
    assert all("Bug" in p["types"] for p in data["pokemon"])


def test_bug_endpoint_matches_type_filter(client):
    bug = client.get("/pokemon/bug").get_json()
    filtered = client.get("/pokemon?type=bug").get_json()
    assert bug == filtered


@pytest.mark.parametrize("name", [
    "PIKACHU",
    "pikachu",
    "PiKaChU",
])
def test_name_lookup_case_variations(client, name):
    response = client.get(f"/pokemon/name/{name}")
    assert response.status_code == 200
    assert response.get_json()["id"] == 25


@pytest.mark.parametrize("pokemon_type", [
    "POISON",
    "PoIsOn",
])
def test_secondary_type_case_variations(client, pokemon_type):
    response = client.get(
        f"/pokemon?type={pokemon_type}"
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["count"] == 9
    assert all("Poison" in p["types"] for p in data["pokemon"])


@pytest.mark.parametrize("stats, expected", [
    ({"hp": 35, "attack": 55, "defense": 40, "speed": 90}, 220),
    ({"hp": 100, "attack": 100, "defense": 100, "speed": 100}, 400),
])
def test_total_stats_helper(stats, expected):
    assert total_stats(stats) == expected


@pytest.mark.parametrize("pokemon_id, expected", [
    (25, "Pikachu"),
    (999, None),
])
def test_find_by_id_helper(pokemon_id, expected):
    result = find_by_id(pokemon_id)

    if expected is None:
        assert result is None
    else:
        assert result["name"] == expected
