from app import db

class Cita(db.Model):
    __tablename__ = 'citas'
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String, nullable=False)
    hora = db.Column(db.String, nullable=False)
    
    medico_id = db.Column(db.Integer, db.ForeignKey('medicos.id'), nullable=False)
    paciente_id = db.Column(db.Integer, db.ForeignKey('pacientes.id'), nullable=False)

    def __repr__(self):
        return f"<Cita {self.fecha} {self.hora}>"