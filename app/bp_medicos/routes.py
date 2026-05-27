from flask import request, render_template, redirect, url_for, Blueprint
from app import db
from app.bp_medicos.models import Medico

bp_medicos = Blueprint('bp_medicos', __name__, template_folder='templates')

@bp_medicos.route('/')
def index():
    medicos = Medico.query.all()
    return render_template('medicos/index.html', medicos=medicos)

@bp_medicos.route("/create", methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('medicos/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        especialidad = request.form.get('especialidad')
        # Crear un objeto medico
        medico = Medico(nombre=nombre, especialidad=especialidad)
        # insertar en la base de datos a traves del ORM
        db.session.add(medico)
        db.session.commit()
        # redireccion al listado de pacientes
        return redirect(url_for('bp_medicos.index'))

@bp_medicos.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    medico = Medico.query.get_or_404(id)
    if request.method == 'POST':
        medico.nombre = request.form.get('nombre')
        medico.especialidad = request.form.get('especialidad')
        db.session.commit()
        # redireccion al listado de pacientes
        return redirect(url_for('bp_medicos.index'))
    return render_template('medicos/edit.html', medico=medico)

@bp_medicos.route('/delete/<int:id>', methods=['POST','GET'])
def delete(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    # redireccion al listado de pacientes
    return redirect(url_for('bp_medicos.index'))