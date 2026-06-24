from flask import Flask, jsonify, request
import time

app = Flask(__name__)

items = {
    1: {"id": 1, "name": "keyboard", "price": 10.5},
    2: {"id": 2, "name": "better keyboard", "price": 20.0},
}
_next_id = 3


@app.get("/health")
def health():
    return jsonify(status="UP")


@app.get("/api/items")
def list_items():
    return jsonify(list(items.values()))


@app.get("/api/items/<int:item_id>")
def get_item(item_id):
    item = items.get(item_id)
    if not item:
        return jsonify(error="not found"), 404
    return jsonify(item)


@app.post("/api/items")
def create_item():
    global _next_id
    data = request.get_json(silent=True) or {}
    item = {"id": _next_id, "name": data.get("name", "fara nume"), "price": data.get("price", 0)}
    items[_next_id] = item
    _next_id += 1
    return jsonify(item), 201


@app.delete("/api/items/<int:item_id>")
def delete_item(item_id):
    if item_id in items:
        del items[item_id]
        return "", 204
    return jsonify(error="not found"), 404


@app.route("/echo", methods=["GET", "POST", "PUT", "DELETE"])
def echo():
    return jsonify(
        method=request.method,
        path=request.path,
        args=request.args.to_dict(),
        headers=dict(request.headers),
        body=request.get_data(as_text=True),
    )


@app.get("/slow")
def slow():
    seconds = request.args.get("seconds", default=2, type=float)
    time.sleep(seconds)
    return jsonify(slept=seconds)


@app.get("/status/<int:code>")
def status(code):
    return jsonify(forced_status=code), code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)