import discord
from discord.ext import commands
import os
import random


from models.clasificador import detect_basura
from models.models import modelos

TOKEN = open("token.txt").read().strip()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)


#CONSEJOS EN GENERAL
consejos = [
    "Ten en tu cocina dos tachops diferentes, uno para tu basura del dia a dia y otro para los residuos que puedes reutilizar.",
    "Lava los fraascos o botellas que vayas a reciclar para que no sean reutilizados sucios y no causen malos olores",
    "Antes de botar una botella de plastico o caja de carton aplastala para que ais no ocupe mas espacio",
    "Compra bolsas que sean reutilizables y llevalas siempre cuando comopres asi no gastas en bolsas de plastico",
    "Busca lugares en dopnde recilcne residuos cerca de tu casa ",
    "Recicla lo más que puedas",
    "Ten tachos diferentes para cada tipo de basura",
]

# consejos de plastico
consejos_plastico = [
    "Cuando vayas a comprar lleva tu propia bolsa o mochila, asi no te dan bolsas plasticas.",
    "Compra la fruta y verdura suelta, no la que viene envuelta en plastico.",
    "Si un producto tiene mucho plastico encima, mejor busca otro.",
    "Llena tu botella con agua de tu casa en vez de comprar botellas.",
    "Pide tu bebida sin cañita, no la necesitas.",
]

# consejos de vidrio
consejos_vidrio = [
    "Antes de botar un frasco, vacialo y dejalo secar.",
    "Quitale la tapa al frasco, la tapa va en otro tacho.",
    "El vidrio va limpio al tacho plomo.",
    "Si se rompe algo de vidrio no lo agarres con la mano, usa guantes o una escoba.",
]

# consejos de organico
consejos_organico = [
    "Separa los restos de comida del resto de la basura.",
    "Fijate que no se te pase ninguna bolsa o envase con los restos de comida.",
    "Los restos de comida van al tacho marron.",
    "Con las cascaras puedes hacer compost para tus plantas.",
]

# consejos de metal
consejos_metal = [
    "Vacia bien las latas antes de botarlas.",
    "Dales una enjuagada a las latas y dejalas secar.",
    "Si la lata tiene papel o plastico pegado, quitaselo.",
    "Las latas van al tacho amarillo.",
]

# consejos de carton
consejos_carton = [
    "Quitale la cinta y los restos de comida a las cajas.",
    "Aplasta las cajas para que ocupen menos espacio.",
    "No dejes que el carton se moje, mojado ya no se puede reciclar.",
    "El carton va seco al tacho azul.",
]

#TUTORIALES(VIDEOS DE YOUTUBE) PARA RECICLAR
tutoriales = [
    "https://youtu.be/YgES1DyjeGs?si=FVQayF-_6j26gHGi",
    "https://youtu.be/0i99_Lkvjm0?si=iiiyoEUb9QdVQLap",
    "https://youtu.be/0hRmAeqQTB8?si=4z3YE0n-mlfrf7wp",
    "https://youtu.be/RwMcWAxRdV0?si=RKDVN_ILYQbyUGVg",
]

#Retos 
retos = [
    "Hoy no uses ninguna bolsa de plástico.",
    "Lleva tu propia botella o tomatodo todo el día.",
    "Separa la basura de tu casa en orgánico y reciclable por un día.",
    "Junta 5 botellas de plástico, lávalas y aplástalas para reciclar.",
    "Pide tu bebida sin cañita.",
    "Apaga las luces de los cuartos donde no haya nadie.",
    "Reutiliza un frasco o una caja para guardar algo.",
    "Enseña a alguien de tu familia en qué tacho va cada basura.",
    "Báñate en menos de 5 minutos para ahorrar agua.",
    "Junta las cáscaras de fruta del día para hacer compost.",
]

#INFO QUE DA EL BOT SOBRE CADA TIPO DE BASURA DEPSYUES DE CLASIFICAERLA CON $CLASIFICAR
info = {
    "plastico": {
        "tacho": "Blanco",
        "consejos": consejos_plastico,
        "pasos": "1. Vacía el envase. 2. Enjuágalo. 3. Aplástalo. 4. Llévalo al tacho blanco.",
        "dato": "Muchos plásticos tardan cientos de años en degradarse.",
    },
    "vidrio": {
        "tacho": "Plomo",
        "consejos": consejos_vidrio,
        "pasos": "1. Vacía el frasco. 2. Enjuágalo. 3. Quita la tapa. 4. Llévalo al tacho plomo.",
        "dato": "El vidrio a la hora de reciclar se debe poner en papel periodico para que no te cortes",
    },
    "organico": {
        "tacho": "Marrón",
        "consejos": consejos_organico,
        "pasos": "1. Separa los restos de comida. 2. Quita bolsas y envases. 3. Ponlos en el tacho marrón.",
        "dato": "Con los residuos de las frutas y verduras puedes hacer compost para tus plantas",
    },
    "metal": {
        "tacho": "Amarillo",
        "consejos": consejos_metal,
        "pasos": "1. Vacía la lata. 2. Enjuágala. 3. Aplástala. 4. Llévala al tacho amarillo.",
        "dato": "Las latas de aluminio se pueden reciclar muchas veces.",
    },
    "carton": {
        "tacho": "Azul",
        "consejos": consejos_carton,
        "pasos": "1. Quita la cinta y las grapas. 2. Aplana la caja. 3. Mantenla seca. 4. Llévala al tacho azul.",
        "dato": "Una caja grasosa no es reciclable.",
    },
}

#RUTAS DEL MODELO Y LAS ETIQUETAS (vienen de models/models.py)
RUTA_MODELO = modelos["basura"][0]
RUTA_ETIQUETAS = modelos["basura"][1]


#BUSCA EL TIPO DE BASURA SEGUN LA CLASE DETECTADA POR EL MODELO
#(acepta nombres en español, con o sin tilde, y en inglés)
def buscar_tipo(clase):
    clase = str(clase).lower()
    palabras = {
        "plastico": ["plást", "plast"],
        "vidrio": ["vidr", "glass"],
        "organico": ["org", "comida", "food"],
        "metal": ["metal", "lata", "can"],
        "carton": ["cart", "cardboard"],
    }
    for tipo, claves in palabras.items():
        for clave in claves:
            if clave in clase:
                return tipo
    return None

#PREGUNTAS PARTES DEL QUIZ DEL BOT
preguntas = [
    ["¿Dónde va una cáscara de plátano?\n1. Plástico\n2. Orgánico\n3. Vidrio", "2"],
    ["¿Qué haces antes de reciclar una botella?\n1. La quemo\n2. La pinto\n3. La vacío y enjuago", "3"],
    ["Una caja de pizza con mucha grasa...\n1. Va a la basura común\n2. Va al tacho azul\n3. Va al tacho plomo", "1"],
    ["¿Qué significan las 3R?\n1. Romper, Rasgar, Reciclar\n2. Reducir, Reutilizar, Reciclar\n3. Recoger, Regalar, Rentar", "2"],
    ["¿De qué color es el tacho para vidrio?\n1. Plomo\n2. Marrón\n3. Amarillo", "1"],
]

#TU NIVEL SEGUN LOS PUNTOS QUIE TIENES
def ver_nivel(total):
    if total >= 50:
        return "Super eco"
    elif total >= 20:
        return "En progreso"
    else:
        return "Falta aprender mas"


#PUNTOS QUE TE DA EL QUIZ
puntos = {}


def sumar_puntos(usuario, cantidad):
    puntos[usuario] = puntos.get(usuario, 0) + cantidad
    return puntos[usuario]


#todos los comandos del bot se encuentran en este archivo (12 comandos en total)
@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def hello(ctx):
    await ctx.send("Holisss, gracias por usar este bot. Escribe $ayuda y te mostrare que puedo hacer.")


@bot.command()
async def ayuda(ctx):
    await ctx.send("""**Comandos del bot**
$clasificar - Mándame una imagen y te diré qué tipo de basura es.
$consejo, $plastico, $vidrio, $organico, $metal, $carton - Consejos de reciclaje.
$tutorial - Te doy un tutorial para reciclar más efectivamente.
$quiz - Un juego para reforzar lo que aprendiste sobre el reciclaje.
$puntos - Tus puntos en el juego.
$reto - Un reto ecológico para hacer hoy.""")


@bot.command()
async def clasificar(ctx):
    if not ctx.message.attachments:
        await ctx.send("Mándame una foto junto con el comando $clasificar")
        return

    archivo = ctx.message.attachments[0]
    os.makedirs("imagenes", exist_ok=True)
    ruta = os.path.join("imagenes", archivo.filename)
    await archivo.save(ruta)

    # si algo falla, el bot te dice el error en Discord en vez de quedarse callado
    try:
        clase, confianza = detect_basura(
            path_image=ruta,
            path_model=RUTA_MODELO,
            path_labels=RUTA_ETIQUETAS
        )
    except Exception as e:
        await ctx.send(f"Hubo un error al clasificar: {e}")
        print("ERROR en clasificar:", repr(e))
        return

    print("El modelo detectó:", repr(clase))
    tipo = buscar_tipo(clase)

    if tipo is None:
        await ctx.send(f"Detecté {clase}, pero no sé en qué tacho va.")
        return

    await ctx.send(f"Es **{tipo}** (confianza: {confianza * 100:.2f}%).")
    await menu_despues_de_clasificar(ctx, tipo)


async def menu_despues_de_clasificar(ctx, tipo):
    datos = info[tipo]

    await ctx.send(f"""Va en el tacho **{datos['tacho']}**.
Escoge una opcion:
1 - Un consejo
2 - Un secreto ecologico
3 - Un tutorial
0 - Salir""")

    def es_del_usuario(mensaje):
        return mensaje.author == ctx.author and mensaje.channel == ctx.channel

    while True:
        respuesta = await bot.wait_for("message", check=es_del_usuario)
        opcion = respuesta.content.strip()

        if opcion.startswith("$"):
            return

        if opcion == "1":
            await ctx.send(random.choice(datos["consejos"]))
        elif opcion == "2":
            await ctx.send(datos["dato"])
        elif opcion == "3":
            await ctx.send(random.choice(tutoriales))
        elif opcion == "0":
            await ctx.send("Byeeeee")
            return
        else:
            await ctx.send("Di lo que quieres hacer poniendo los numeros ")


@bot.command()
async def consejo(ctx):
    await ctx.send(random.choice(consejos))

@bot.command()
async def plastico(ctx):
    await ctx.send(random.choice(consejos_plastico))


@bot.command()
async def vidrio(ctx):
    await ctx.send(random.choice(consejos_vidrio))


@bot.command()
async def organico(ctx):
    await ctx.send(random.choice(consejos_organico))


@bot.command()
async def metal(ctx):
    await ctx.send(random.choice(consejos_metal))


@bot.command()
async def carton(ctx):
    await ctx.send(random.choice(consejos_carton))


@bot.command()
async def tutorial(ctx):
    await ctx.send(f"Tutorial recomendado:\n{random.choice(tutoriales)}")


@bot.command()
async def quiz(ctx):
    pregunta = random.choice(preguntas)
    await ctx.send(pregunta[0] + "\n(Responde con el número)")

    def es_del_usuario(mensaje):
        return mensaje.author == ctx.author and mensaje.channel == ctx.channel

    respuesta = await bot.wait_for("message", check=es_del_usuario)

    if respuesta.content.strip() == pregunta[1]:
        total = sumar_puntos(ctx.author.id, 10)
        await ctx.send(f"Esta bien la respuesta, ganaste 10 puntos (total: {total})")
    else:
        await ctx.send(f"La respuesta verdadera era {pregunta[1]}.")


@bot.command(name="puntos")
async def ver_puntos(ctx):
    total = puntos.get(ctx.author.id, 0)
    await ctx.send(f"Tienes {total} puntos. Nivel: {ver_nivel(total)}")

@bot.command()
async def reto(ctx):
    await ctx.send(f"Tu reto es: **{random.choice(retos)}**")


bot.run("TOKEN")