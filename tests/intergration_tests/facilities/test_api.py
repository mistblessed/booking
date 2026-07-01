

async def test_add_facilities(ac):
    facilities_title = "WI-FI"
    response = await ac.post(
        '/facilities',
        json={
            'title': facilities_title
        }
        )
    assert response.status_code == 200
    res = response.json()
    assert isinstance(res, dict)
    assert res["data"]["title"] == facilities_title
    assert "data" in res


async def test_get_facilities(ac):
    response = await ac.get('/facilities')
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    

