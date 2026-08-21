import json
from aiohttp import web
import asyncio
import json
from aiohttp import web


async def get_nft(request):
    model = request.query.get("model")
    background = request.query.get("background")
    marketplace = request.query.get("marketplace")

    api_data = load_mock_api()

    try:
        nft_data = api_data["nfts"][model][background]
    except KeyError:
        return web.json_response(
            {"error": "NFT not found"},
            status=404
        )

    if marketplace:
        if marketplace not in nft_data:
            return web.json_response(
                {"error": "Unknown marketplace"},
                status=400
            )

        marketplace_data = nft_data[marketplace]

        return web.json_response({
            "model": model,
            "background": background,
            "floor_price": marketplace_data["floor_price"],
            "sales_7d": marketplace_data["sales_7d"]
        })

    return web.json_response({
        "model": model,
        "background": background,
        "last_sale": nft_data["last_sale"],
        "model_price": nft_data["model_price"],
        "background_price": nft_data["background_price"],
        "buy_price": nft_data["buy_price"]
    })
def load_mock_api():
    with open("mock_api.json", "r", encoding="utf-8") as file:
        return json.load(file)
async def test_error(request):
    return web.json_response(
        {"error": "Temporary server error"},
        status=503
    )
async def test_timeout(request):
    await asyncio.sleep(10)

    return web.json_response(
        {"status": "ok"}
    )
app = web.Application()

app.router.add_get(
    "/test-error",
    test_error
)

app.router.add_get(
    "/test-timeout",
    test_timeout
)

app.router.add_get("/nft", get_nft)


if __name__ == "__main__":
    web.run_app(app, host="127.0.0.1", port=8080)