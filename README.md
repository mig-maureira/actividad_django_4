• ¿Qué aprendiste sobre el flujo entre formulario, vista y template?
Es conveniente diseñar los formularios desde el backend, comenzando por definir los modelos que determinan la estructura de la base de datos (campos y relaciones como claves foráneas). Luego se establecen las reglas de validación y el tipo de datos permitidos mediante formularios en Django. Finalmente, se define cómo el usuario visualizará e interactuará con el formulario en el frontend.
• ¿Cuál es la ventaja de usar ModelForm?
Permite Validar automaticamente los datos de usuarios de manera segura y organizada, detectando campos obligatorios, limpiando datos, evitando errores y problemas de seguridad y verificando los tipos de datos ingresados.


# actividad_django_4

Instrucciones
Crea una carpeta llamada actividad_m6_l4. Dentro del proyecto Django que has venido trabajando, realiza
lo siguiente:

1. Crear una clase Form personalizada
• En el archivo forms.py de tu app, crea un formulario llamado ContactoForm con los campos:
nombre, correo y mensaje.
• Agrega validación para que el campo mensaje tenga al menos 10 caracteres.

2. Vista y template asociados
• Crea una vista basada en funciones o clases que reciba y procese el formulario.
• Usa el patrón típico if request.method == "POST": para manejar el envío.
• Crea un template contacto.html donde se despliegue el formulario.
Puedes usar {{ form.as_p }} o renderizar los campos manualmente.
• Muestra errores de validación bajo cada campo si los hay.

3. Reutilización de plantillas
• Extiende una plantilla base (base.html) para estructurar la vista contacto.html.
• Usa bloques {% block content %} y {% extends "base.html" %}.

4. Opcional: Usar ModelForm y Binding
• Crea un modelo ConsultaContacto que almacene los mensajes enviados.
• Crea un formulario basado en ModelForm y conecta la vista para guardar los datos.