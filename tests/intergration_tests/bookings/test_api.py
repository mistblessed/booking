import pytest


@pytest.mark.parametrize(
    "room_id, date_from, date_to, status_code",
    [
        (1, "2026-05-28", "2026-10-28", 200),
        (1, "2026-05-28", "2026-10-28", 200),
        (1, "2026-05-28", "2026-10-28", 200),
        (1, "2026-05-28", "2026-10-28", 200),
        (1, "2026-05-28", "2026-10-28", 200),
        (1, "2026-05-28", "2026-10-28", 500),
    ],
)
async def test_add_booking(
    room_id,
    date_from,
    date_to,
    status_code,
    db,
    authenticated_ac,
):
    # rooms_id= (await db.rooms.get_all(1))[0].id
    response = await authenticated_ac.post(
        "/booking",
        json={
            "rooms_id": room_id,
            "date_to": date_to,
            "date_from": date_from,
        },
    )
    assert response.status_code == status_code
    if status_code == 200:
        res = response.json()
        assert res["status"] == "ok"
        assert isinstance(res, dict)
        assert "data" in res


@pytest.fixture(scope="module")
async def delete_all_bookings(db_module):
    await db_module.bookings.delete()
    await db_module.commit()


@pytest.mark.parametrize(
    "room_id, date_from, date_to, cnt_book",
    [
        (1, "2026-05-28", "2026-10-28", 1),
        (1, "2026-05-28", "2026-10-28", 2),
    ],
)
async def test_add_and_get_my_bookings(
    room_id,
    date_from,
    date_to,
    cnt_book,
    delete_all_bookings,
    authenticated_ac,
):
    response = await authenticated_ac.post(
        "/booking",
        json={
            "rooms_id": room_id,
            "date_to": date_to,
            "date_from": date_from,
        },
    )
    assert response.status_code == 200

    response_book = await authenticated_ac.get("/booking/me")

    assert response_book.status_code == 200
    print(len(response_book.json()))
    assert len(response_book.json()) == cnt_book
