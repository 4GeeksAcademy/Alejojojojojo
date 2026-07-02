from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional

db = SQLAlchemy()


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    favorites: Mapped[list["Favorite"]] = relationship("Favorite", back_populates="user", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
        }


class People(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    birth_year: Mapped[Optional[str]] = mapped_column(String(20))
    eye_color: Mapped[Optional[str]] = mapped_column(String(50))
    gender: Mapped[Optional[str]] = mapped_column(String(50))
    hair_color: Mapped[Optional[str]] = mapped_column(String(50))
    height: Mapped[Optional[str]] = mapped_column(String(10))
    mass: Mapped[Optional[str]] = mapped_column(String(10))
    skin_color: Mapped[Optional[str]] = mapped_column(String(50))
    homeworld: Mapped[Optional[str]] = mapped_column(String(120))
    favorites: Mapped[list["Favorite"]] = relationship("Favorite", back_populates="people", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "birth_year": self.birth_year,
            "eye_color": self.eye_color,
            "gender": self.gender,
            "hair_color": self.hair_color,
            "height": self.height,
            "mass": self.mass,
            "skin_color": self.skin_color,
            "homeworld": self.homeworld,
        }


class Planet(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    climate: Mapped[Optional[str]] = mapped_column(String(100))
    diameter: Mapped[Optional[str]] = mapped_column(String(20))
    gravity: Mapped[Optional[str]] = mapped_column(String(50))
    orbital_period: Mapped[Optional[str]] = mapped_column(String(20))
    population: Mapped[Optional[str]] = mapped_column(String(30))
    rotation_period: Mapped[Optional[str]] = mapped_column(String(20))
    surface_water: Mapped[Optional[str]] = mapped_column(String(20))
    terrain: Mapped[Optional[str]] = mapped_column(String(100))
    favorites: Mapped[list["Favorite"]] = relationship("Favorite", back_populates="planet", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "diameter": self.diameter,
            "gravity": self.gravity,
            "orbital_period": self.orbital_period,
            "population": self.population,
            "rotation_period": self.rotation_period,
            "surface_water": self.surface_water,
            "terrain": self.terrain,
        }


class Favorite(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    planet_id: Mapped[Optional[int]] = mapped_column(ForeignKey("planet.id"))
    people_id: Mapped[Optional[int]] = mapped_column(ForeignKey("people.id"))
    user: Mapped["User"] = relationship("User", back_populates="favorites")
    planet: Mapped[Optional["Planet"]] = relationship("Planet", back_populates="favorites")
    people: Mapped[Optional["People"]] = relationship("People", back_populates="favorites")

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "planet": self.planet.serialize() if self.planet else None,
            "people": self.people.serialize() if self.people else None,
        }