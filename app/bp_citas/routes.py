from flask import request, render_template, redirect, url_for, Blueprint
from app import db
from app.bp_citas.models import Cita
from app.bp_medicos.models import Medico
from app.bp_pacientes.models import Paciente

bp_citas = Blueprint('bp_citas', __name__, template_folder='templates')

@bp_citas.route('/citas')
def index():
    citas = Cita.query.all()
    return render_template('citas/index.html', citas=citas)

@bp_citas.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'GET':
        medicos = Medico.query.all()
        pacientes = Paciente.query.all()
        return render_template('citas/create.html', medicos=medicos, pacientes=pacientes)
    elif request.method == 'POST':
        fecha = request.form.get('fecha')
        hora = request.form.get('hora')
        medico_id = request.form.get('medico_id')
        paciente_id = request.form.get('paciente_id')
        # Crear un objeto cita
        cita = Cita(fecha=fecha, hora=hora, medico_id=medico_id, paciente_id=paciente_id)
        # insertar en la base de datos a traves del ORM
        db.session.add(cita)
        db.session.commit()
        # redireccion al listado de citas
        return redirect(url_for('bp_citas.index'))
    
@bp_citas.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    cita = Cita.query.get_or_404(id)
    if request.method == 'POST':
        cita.fecha = request.form.get('fecha')
        cita.hora = request.form.get('hora')
        cita.medico_id = request.form.get('medico_id')
        cita.paciente_id = request.form.get('paciente_id')
        db.session.commit()
        # redireccion al listado de citas
        return redirect(url_for('bp_citas.index'))
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template('citas/edit.html', cita=cita, medicos=medicos, pacientes=pacientes)

@bp_citas.route('/delete/<int:id>', methods=['POST','GET'])
def delete(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    # redireccion al listado de citas
    return redirect(url_for('bp_citas.index'))