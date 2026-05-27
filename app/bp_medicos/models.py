from app import db

class Medico(db.Model):
    __tablename__ = 'medicos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    especialidad = db.Column(db.String, nullable=False)
    
    citas = db.relationship('Cita', backref='medico', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Medico {self.nombre}>"
