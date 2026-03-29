from app.database import db


class RunEvent(db.Model):
    __tablename__ = "run_events"

    id = db.Column(db.Integer, primary_key=True)
    level_id = db.Column(db.Integer, nullable=False, index=True)
    timestamp = db.Column(db.String(64), nullable=False)
    x_position = db.Column(db.Float, nullable=False, index=True)
    game_mode = db.Column(db.String(32), nullable=False, index=True)
    attempt = db.Column(db.Integer, nullable=False, index=True)

    def to_dict(self):
        return {
            "id": self.id,
            "level_id": self.level_id,
            "timestamp": self.timestamp,
            "x_position": self.x_position,
            "game_mode": self.game_mode,
            "attempt": self.attempt,
        }
