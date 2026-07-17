async def test_decode_rejects_missing_extension_key(client):
    response = await client.post(
        "/v1/briefs/decode", json={"text": "hello"}, headers={"X-Extension-Api-Key": ""}
    )

    assert response.status_code == 401


async def test_decode_rejects_wrong_extension_key(client):
    response = await client.post(
        "/v1/briefs/decode", json={"text": "hello"}, headers={"X-Extension-Api-Key": "wrong"}
    )

    assert response.status_code == 401


async def test_health_does_not_require_extension_key(client):
    response = await client.get("/health", headers={"X-Extension-Api-Key": ""})

    assert response.status_code == 200
