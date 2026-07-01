


from httpx import ASGITransport, AsyncClient
import pytest

from src.main import app

@pytest.mark.asyncio(loop_scope="session")
async def test_auth_flow(ac):
    login = 'misthyper'
    email = 'blabla@gmail.com'
    password = "gdkgos3w"
    
    # /register
    res_reg = await ac.post("/auth/register",
                    json={
                        "login": login,
                        "email": email,
                        "password": password
                    }
                    )
    
    assert res_reg.status_code == 200

    # /login
    res_login = await ac.post("/auth/login",
                json={
                    "email":email,
                    "password":password,
                })
    cookies = ac.cookies

    assert res_login.status_code == 200
    assert cookies
    assert 'access_token' in cookies

    # /me
    resp_me = await ac.get("/auth/me")
    assert resp_me.status_code == 200
    user = resp_me.json()
    assert user['user']["email"] == email
    assert "id" in user['user']
    assert "password" not in user['user']
    assert "hashed_password" not in user['user']

    # /logout
    resp_logout = await ac.post("/auth/logout")
    assert resp_logout.status_code == 200
    assert 'access_token' not in cookies

        
    