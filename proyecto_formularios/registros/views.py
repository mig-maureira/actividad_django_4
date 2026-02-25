from django.shortcuts import render, redirect
from .forms import RegistroBasicoForm, ContactoForm
from .models import RegistroBasico, Contacto

def registro_basico(request):
    if request.method == "POST":
        form = RegistroBasicoForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            RegistroBasico.objects.create(
                nombre=data["nombre"],
                email=data["email"],
                edad=data["edad"],
                acepta_terminos=data["acepta_terminos"]
            )

            return render(request, "registros/resultado.html", {"data": data})
    else:
        form = RegistroBasicoForm()

    return render(request, "registros/registro.html", {"form": form})
    
def contacto(request):
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            Contacto.objects.create(
                nombre=data["nombre"],
                correo=data["correo"],
                mensaje=data["mensaje"],
            )

            return render(request, "contacto/enviado.html", {"data": data})
    else:
        form = ContactoForm()

    return render(request, "contacto/contacto.html", {"form": form})

def inicio(request):
    # Crear formularios vacíos para cuando la página se carga por primera vez
    form_registro = RegistroBasicoForm()
    form_contacto = ContactoForm()

    # Variable para saber qué modal mostrar en el template
    modal = None

    # Variable para guardar los datos enviados por el usuario
    data = None

    # Verificar si el usuario envió un formulario
    if request.method == "POST":

        # -------- FORMULARIO REGISTRO --------
        # Revisar si el botón del formulario registro fue presionado
        if "registro_submit" in request.POST:

            # Cargar datos enviados en el formulario
            form_registro = RegistroBasicoForm(request.POST)

            # Validar datos (email correcto, campos obligatorios, etc.)
            if form_registro.is_valid():

                # Obtener datos limpios del formulario en formato diccionario
                data = form_registro.cleaned_data

                # Guardar los datos en la base de datos
                # **data significa: nombre=data["nombre"], email=data["email"], etc.
                RegistroBasico.objects.create(**data)

                # Indicar al template que muestre el modal de registro exitoso
                modal = "registro_ok"

        # -------- FORMULARIO CONTACTO --------
        # Revisar si el botón del formulario contacto fue presionado
        elif "contacto_submit" in request.POST:

            # Cargar datos enviados en el formulario contacto
            form_contacto = ContactoForm(request.POST)

            # Validar datos
            if form_contacto.is_valid():

                # Obtener datos limpios
                data = form_contacto.cleaned_data

                # Guardar en base de datos
                Contacto.objects.create(**data)

                # Indicar al template que muestre el modal de contacto exitoso
                modal = "contacto_ok"

    # Renderizar la página index.html enviando variables al template
    return render(request, "index.html", {
        "form_registro": form_registro,  # Para mostrar formulario registro
        "form_contacto": form_contacto,  # Para mostrar formulario contacto
        "modal": modal,                  # Para saber qué modal mostrar
        "data": data,                    # Para mostrar datos ingresados
    })