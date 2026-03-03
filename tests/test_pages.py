def test_hub_page(client):
    res = client.get("/")
    assert res.status_code == 200


def test_node_founder_page(client):
    res = client.get("/node/physics-node")
    assert res.status_code == 200


def test_figure_intro_page(client):
    res = client.get("/node/physics-node/intro")
    assert res.status_code == 200


def test_core_altar_page(client):
    res = client.get("/altar-core/physics-node")
    assert res.status_code == 200
