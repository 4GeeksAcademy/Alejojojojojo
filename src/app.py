"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_swagger import swagger
from flask_cors import CORS
from utils import APIException, generate_sitemap
from admin import setup_admin
from models import db, User, People, Planet, Favorite

app = Flask(__name__)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")
if db_url is not None:
    app.config['SQLALCHEMY_DATABASE_URI'] = db_url.replace("postgres://", "postgresql://")
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:////tmp/test.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)


@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code


@app.route('/')
def sitemap():
    return generate_sitemap(app)


# ─── People ───────────────────────────────────────────────────────────────────

@app.route('/people', methods=['GET'])
def get_all_people():
    people = People.query.all()
    return jsonify([p.serialize() for p in people]), 200


@app.route('/people/<int:people_id>', methods=['GET'])
def get_person(people_id):
    person = People.query.get(people_id)
    if person is None:
        return jsonify({"msg": "Person not found"}), 404
    return jsonify(person.serialize()), 200


@app.route('/people', methods=['POST'])
def create_person():
    body = request.get_json()
    if not body or "name" not in body:
        return jsonify({"msg": "Field 'name' is required"}), 400
    person = People(
        name=body["name"],
        birth_year=body.get("birth_year"),
        eye_color=body.get("eye_color"),
        gender=body.get("gender"),
        hair_color=body.get("hair_color"),
        height=body.get("height"),
        mass=body.get("mass"),
        skin_color=body.get("skin_color"),
        homeworld=body.get("homeworld"),
    )
    db.session.add(person)
    db.session.commit()
    return jsonify(person.serialize()), 201


@app.route('/people/<int:people_id>', methods=['PUT'])
def update_person(people_id):
    person = People.query.get(people_id)
    if person is None:
        return jsonify({"msg": "Person not found"}), 404
    body = request.get_json()
    if "name" in body:
        person.name = body["name"]
    if "birth_year" in body:
        person.birth_year = body["birth_year"]
    if "eye_color" in body:
        person.eye_color = body["eye_color"]
    if "gender" in body:
        person.gender = body["gender"]
    if "hair_color" in body:
        person.hair_color = body["hair_color"]
    if "height" in body:
        person.height = body["height"]
    if "mass" in body:
        person.mass = body["mass"]
    if "skin_color" in body:
        person.skin_color = body["skin_color"]
    if "homeworld" in body:
        person.homeworld = body["homeworld"]
    db.session.commit()
    return jsonify(person.serialize()), 200


@app.route('/people/<int:people_id>', methods=['DELETE'])
def delete_person(people_id):
    person = People.query.get(people_id)
    if person is None:
        return jsonify({"msg": "Person not found"}), 404
    db.session.delete(person)
    db.session.commit()
    return jsonify({"msg": f"Person {people_id} deleted"}), 200


# ─── Planets ──────────────────────────────────────────────────────────────────

@app.route('/planets', methods=['GET'])
def get_all_planets():
    planets = Planet.query.all()
    return jsonify([p.serialize() for p in planets]), 200


@app.route('/planets/<int:planet_id>', methods=['GET'])
def get_planet(planet_id):
    planet = Planet.query.get(planet_id)
    if planet is None:
        return jsonify({"msg": "Planet not found"}), 404
    return jsonify(planet.serialize()), 200


@app.route('/planets', methods=['POST'])
def create_planet():
    body = request.get_json()
    if not body or "name" not in body:
        return jsonify({"msg": "Field 'name' is required"}), 400
    planet = Planet(
        name=body["name"],
        climate=body.get("climate"),
        diameter=body.get("diameter"),
        gravity=body.get("gravity"),
        orbital_period=body.get("orbital_period"),
        population=body.get("population"),
        rotation_period=body.get("rotation_period"),
        surface_water=body.get("surface_water"),
        terrain=body.get("terrain"),
    )
    db.session.add(planet)
    db.session.commit()
    return jsonify(planet.serialize()), 201


@app.route('/planets/<int:planet_id>', methods=['PUT'])
def update_planet(planet_id):
    planet = Planet.query.get(planet_id)
    if planet is None:
        return jsonify({"msg": "Planet not found"}), 404
    body = request.get_json()
    if "name" in body:
        planet.name = body["name"]
    if "climate" in body:
        planet.climate = body["climate"]
    if "diameter" in body:
        planet.diameter = body["diameter"]
    if "gravity" in body:
        planet.gravity = body["gravity"]
    if "orbital_period" in body:
        planet.orbital_period = body["orbital_period"]
    if "population" in body:
        planet.population = body["population"]
    if "rotation_period" in body:
        planet.rotation_period = body["rotation_period"]
    if "surface_water" in body:
        planet.surface_water = body["surface_water"]
    if "terrain" in body:
        planet.terrain = body["terrain"]
    db.session.commit()
    return jsonify(planet.serialize()), 200


@app.route('/planets/<int:planet_id>', methods=['DELETE'])
def delete_planet(planet_id):
    planet = Planet.query.get(planet_id)
    if planet is None:
        return jsonify({"msg": "Planet not found"}), 404
    db.session.delete(planet)
    db.session.commit()
    return jsonify({"msg": f"Planet {planet_id} deleted"}), 200


# ─── Users ────────────────────────────────────────────────────────────────────

@app.route('/users', methods=['GET'])
def get_all_users():
    users = User.query.all()
    return jsonify([u.serialize() for u in users]), 200


@app.route('/users/favorites', methods=['GET'])
def get_user_favorites():
    user_id = request.args.get("user_id", type=int)
    if user_id is None:
        return jsonify({"msg": "Query param 'user_id' is required"}), 400
    user = User.query.get(user_id)
    if user is None:
        return jsonify({"msg": "User not found"}), 404
    return jsonify([f.serialize() for f in user.favorites]), 200


# ─── Favorites ────────────────────────────────────────────────────────────────

@app.route('/favorite/planet/<int:planet_id>', methods=['POST'])
def add_favorite_planet(planet_id):
    body = request.get_json()
    if not body or "user_id" not in body:
        return jsonify({"msg": "Field 'user_id' is required in the request body"}), 400
    user_id = body["user_id"]
    if User.query.get(user_id) is None:
        return jsonify({"msg": "User not found"}), 404
    if Planet.query.get(planet_id) is None:
        return jsonify({"msg": "Planet not found"}), 404
    existing = Favorite.query.filter_by(user_id=user_id, planet_id=planet_id).first()
    if existing:
        return jsonify({"msg": "Planet already in favorites"}), 409
    favorite = Favorite(user_id=user_id, planet_id=planet_id)
    db.session.add(favorite)
    db.session.commit()
    return jsonify(favorite.serialize()), 201


@app.route('/favorite/people/<int:people_id>', methods=['POST'])
def add_favorite_people(people_id):
    body = request.get_json()
    if not body or "user_id" not in body:
        return jsonify({"msg": "Field 'user_id' is required in the request body"}), 400
    user_id = body["user_id"]
    if User.query.get(user_id) is None:
        return jsonify({"msg": "User not found"}), 404
    if People.query.get(people_id) is None:
        return jsonify({"msg": "Person not found"}), 404
    existing = Favorite.query.filter_by(user_id=user_id, people_id=people_id).first()
    if existing:
        return jsonify({"msg": "Person already in favorites"}), 409
    favorite = Favorite(user_id=user_id, people_id=people_id)
    db.session.add(favorite)
    db.session.commit()
    return jsonify(favorite.serialize()), 201


@app.route('/favorite/planet/<int:planet_id>', methods=['DELETE'])
def delete_favorite_planet(planet_id):
    body = request.get_json()
    if not body or "user_id" not in body:
        return jsonify({"msg": "Field 'user_id' is required in the request body"}), 400
    user_id = body["user_id"]
    favorite = Favorite.query.filter_by(user_id=user_id, planet_id=planet_id).first()
    if favorite is None:
        return jsonify({"msg": "Favorite not found"}), 404
    db.session.delete(favorite)
    db.session.commit()
    return jsonify({"msg": f"Planet {planet_id} removed from favorites"}), 200


@app.route('/favorite/people/<int:people_id>', methods=['DELETE'])
def delete_favorite_people(people_id):
    body = request.get_json()
    if not body or "user_id" not in body:
        return jsonify({"msg": "Field 'user_id' is required in the request body"}), 400
    user_id = body["user_id"]
    favorite = Favorite.query.filter_by(user_id=user_id, people_id=people_id).first()
    if favorite is None:
        return jsonify({"msg": "Favorite not found"}), 404
    db.session.delete(favorite)
    db.session.commit()
    return jsonify({"msg": f"Person {people_id} removed from favorites"}), 200


if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=False)