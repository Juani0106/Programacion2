from enum import Enum
from abc import ABC, abstractmethod
import random
from typing import Optional
import time
###### ENUMS ######
#COLORES:
class Color(Enum):
    MARRON = "MARRON"
    NARANJA = "NARANJA"
    ROSA = "ROSA"
    VIOLETA = "VIOLETA"

#ACCIONES:
class Accion(Enum):
    TOMA_DOS = "TOMA_DOS"
    REVERSA = "REVERSA"
    SALTA = "SALTA"
    TOMA_CUATRO = "TOMA_CUATRO"
###### ENUMS ######

###### CLASES PARA EL MAZO ######
#CLASE NAIPE (abstracta)
class Naipe(ABC):
    def __init__(self):
        self.color_reverso = "AZUL"

    @property
    @abstractmethod
    def color(self) -> Color:
        pass

    @property
    @abstractmethod
    def numero(self) -> Optional[int]:
        pass

    @property
    @abstractmethod
    def accion(self) -> Optional[Accion]:
        pass

    @abstractmethod
    def mostrarCarta(self) -> str:
        pass

    def puedeJugarseSobre(self, otra: 'Naipe') -> bool:
        #Verifica si esta carta puede jugarse sobre otra 
        # Se verifica si el color o el valor/acción coinciden
        if self.color == otra.color:
            return True
        if isinstance(self, NaipeNumerico) and isinstance(otra, NaipeNumerico):
            return self.numero == otra.numero
        elif isinstance(self, NaipeDeAccion) and isinstance(otra, NaipeDeAccion):
            return self.accion == otra.accion
        elif isinstance(self, NaipeDeAccion) and isinstance(otra, NaipeNumerico):
            # Solo coincide por color si es acción sobre número, ya se verificó arriba.
            return False 
        return False

###### CLASES NAIPES ######
class NaipeNumerico(Naipe):
    def __init__(self, numero: int, color: Color):
        super().__init__()
        self.__numero = numero  
        self.__color = color    

    @property
    def color(self) -> Color:
        return self.__color

    @property
    def numero(self) -> int:
        return self.__numero

    @property
    def accion(self) -> Optional[Accion]:
        return None # Las cartas numéricas no tienen acción

    def mostrarCarta(self) -> str:
        return f"{self.numero} {self.color.value}"

class NaipeDeAccion(Naipe):
    def __init__(self, accion: Accion, color: Color):
        super().__init__()
        self.__accion = accion 
        self.__color = color   

    @property
    def color(self) -> Color:
        return self.__color

    @property
    def numero(self) -> Optional[int]:
        return None # Las cartas de acción no tienen número

    @property
    def accion(self) -> Accion:
        return self.__accion
    
    def mostrarCarta(self) -> str:
        return f"{self.accion.value} {self.color.value}"
###### CLASES NAIPE ######

###### CLASE MAZO ######
class Mazo:
    def __init__(self): #Metodo Mazo()
        self.__cartas: list[Naipe] = []
    
    @property
    def cartas(self) -> list[Naipe]:
        return self.__cartas
    
    def generarCartas(self):
        self.generarNaipeNumerico()
        self.generarNaipeDeAccion()
    
    def generarNaipeNumerico(self):
        MIN_VALOR = 1
        MAX_VALOR = 9
        colores = list(Color)
        # RECORRER LISTA DE COLORES
        for color_actual in colores:
            # POR CADA COLOR IR DEL 1 AL 9
            for i in range(MIN_VALOR, MAX_VALOR + 1):
                # GENERAR 2 CARTAS POR NUMERO
                for _ in range(2):
                    self.cartas.append(NaipeNumerico(i, color_actual))
    
    def generarNaipeDeAccion(self):
        acciones = list(Accion)
        colores = list(Color)
        # RECORRER LISTA DE COLORES
        for color_actual in colores:
            # RECORRER LISTA DE ACCIONES
            for accion_actual in acciones:
                # SI LA ACCION ES TOMA DOS, REVERSA o SALTA
                if accion_actual in [Accion.TOMA_DOS, Accion.REVERSA, Accion.SALTA]:
                    # SE GENERAN 2 CARTAS POR COLOR
                    for _ in range(2):
                        self.cartas.append(NaipeDeAccion(accion_actual, color_actual))
                else:
                    # SINO (SI ES UN TOMA CUATRO) SE GENERA 1 CARTA POR COLOR
                    self.cartas.append(NaipeDeAccion(accion_actual, color_actual))
    
    def reemplazarCartas(self, nuevas_cartas: list[Naipe]):
        self.__cartas = nuevas_cartas

    def estaVacio(self) -> bool:
        return len(self.cartas) == 0
        
    def mezclar(self):
        random.shuffle(self.cartas)

    def insertarCarta(self, indice: int, carta):
        self.cartas.insert(indice, carta)

    def agregarCarta(self, carta):
        self.cartas.append(carta)

    def tomarCarta(self) -> Optional[Naipe]:
        # Toma una carta del mazo
        if not self.estaVacio():
            return self.cartas.pop()
        return None
    
    def cantidadCartas(self) -> int:
        return len(self.cartas)

    def obtenerCartaPozo(self) -> Optional[Naipe]:
        # Retorna la carta superior del pozo
        if self.cartas:
            return self.cartas[-1]
        return None
###### CLASE MAZO ######

###### CLASE JUGADOR ######
class Jugador:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.__mano: list[Naipe] = []
        self.__dijoAdna = False
    
    @property
    def mano(self) -> list[Naipe]:
        return self.__mano
    
    @property
    def dijoAdna(self):
        return self.__dijoAdna
    
    @dijoAdna.setter
    def dijoAdna(self, valor: bool):
        self.__dijoAdna = valor
    
    def recibirCarta(self, carta: Naipe) -> None:
        self.__mano.append(carta)
        self.__dijoAdna = False

    def mostrarMano(self):
        print(f"Jugador: {self.nombre}")
        print(f"Cantidad de cartas: {len(self.__mano)}")
        for i, carta in enumerate(self.__mano):
            print(f"  {i}: {carta.mostrarCarta()}")
    
    def cantidadCartas(self) -> int:
        return len(self.__mano)

    def descartarseDe(self, indice: int) -> Optional[Naipe]:
        if 0 <= indice < len(self.__mano):
            return self.__mano.pop(indice)
        return None
    
    def elegirCarta(self, cartaPozo: Naipe, accionAcumulada: dict, contexto_juego: Optional[dict] = None) -> Optional[int]:
        # Humano elige carta manualmente
        print(f"Turno de {self.nombre}")
        while True:
            opcion = input(f"Elija carta por su indice 0 hasta {len(self.__mano)-1}, 'p' para tomar carta y pasar o 'a' para cantar ADNÁ: ").strip().lower()
            
            if opcion == 'p':
                return -1
            
            elif opcion == 'a':
                if self.cantidadCartas() <= 2:
                    self.__dijoAdna = True
                    print(f"¡{self.nombre} dijo ADNÁ!")
                    continue  # Volver a pedir que juegue una carta
                else:
                    print(f"No puedes cantar ADNÁ todavía (tienes {self.cantidadCartas()} cartas).")
                    continue
                
            try:
                indice = int(opcion)
                if 0 <= indice < len(self.__mano):
                    carta_elegida = self.__mano[indice]
                    # Verificar si la carta es válida
                    if accionAcumulada["cantidad"] > 0:
                        if isinstance(carta_elegida, NaipeDeAccion) and carta_elegida.accion == accionAcumulada["tipo"]:
                            return indice
                        else:
                            print("No puedes jugar esa carta. Debes jugar otra carta de acción acumulada o pasar.")
                            time.sleep(3)
                            continue
                    else:
                        if carta_elegida.puedeJugarseSobre(cartaPozo):
                            return indice
                        else:
                            print("Esa carta no se puede jugar sobre la carta del pozo.")
                            time.sleep(3)
                            continue
                else:
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
###### CLASE JUGADOR ######

###### CLASE ROBOT ######
class Robot(Jugador):
    def __init__(self, nombre:str, estrategia: str):
        super().__init__(nombre)
        self.__estrategia = estrategia

    @property
    def estrategia(self):
        return self.__estrategia 
    
    def cantarAdna(self):
        # Robot canta automáticamente cuando tiene 1 carta
        if self.cantidadCartas() == 1:
            self.dijoAdna = True
            print(f"{self.nombre} (Robot) dijo ADNÁ")
            time.sleep(3)
            return True
        return False
    
    def elegirCarta(self, cartaPozo: Naipe, accionAcumulada: dict, contexto_juego: dict) -> Optional[int]:
        # Robot elige carta según estrategia 
        cartas_jugables = []
        
        if accionAcumulada["cantidad"] > 0:
            # Buscar cartas del mismo tipo de acción
            tipo_accion = accionAcumulada["tipo"]
            for i, carta in enumerate(self.mano):
                if isinstance(carta, NaipeDeAccion) and carta.accion == tipo_accion:
                    cartas_jugables.append(i)
        else:
            # Buscar cartas compatibles
            for i, carta in enumerate(self.mano):
                if carta.puedeJugarseSobre(cartaPozo):
                    cartas_jugables.append(i)

        if not cartas_jugables:
            return None
        
        mazo_restante = contexto_juego["mazo_restante"]
        conteo_oponentes = contexto_juego["conteo_oponentes"]
        oponente_vulnerable = min(conteo_oponentes, key=conteo_oponentes.get)
        cartas_oponente = conteo_oponentes[oponente_vulnerable]

        if self.__estrategia == "agresiva": #Estrategia agresiva
            if cartas_oponente <= 3:
                for indice in cartas_jugables:
                    carta = self.mano[indice]
                    if isinstance(carta, NaipeDeAccion) and carta.accion in [Accion.TOMA_CUATRO, Accion.TOMA_DOS]:
                        return indice

            # Buscar SALTA o REVERSA
            for indice in cartas_jugables:
                carta = self.mano[indice]
                if isinstance(carta, NaipeDeAccion) and carta.accion in [Accion.SALTA, Accion.REVERSA]:
                    return indice
                
            # Buscar carta numérica más alta
            mejor_indice = cartas_jugables[0]
            mejor_numero = 0
            for indice in cartas_jugables:
                carta = self.mano[indice]
                if isinstance(carta, NaipeNumerico) and carta.numero > mejor_numero:
                    mejor_numero = carta.numero
                    mejor_indice = indice
            return mejor_indice
        
        else:  #Estrategia Conservadora
            #Busca cartas numericas
            if mazo_restante >= 15:
                mejor_indice = None
                mejor_numero = 10
                for indice in cartas_jugables:
                    carta = self.mano[indice]
                    if isinstance(carta, NaipeNumerico) and carta.numero < mejor_numero:
                        mejor_numero = carta.numero
                        mejor_indice = indice
                return mejor_indice
            #Busca cartas de accion
            else:
                for indice in cartas_jugables:
                    carta = self.mano[indice]
                    if isinstance(carta, NaipeDeAccion) and carta.accion in [Accion.REVERSA, Accion.SALTA]:
                        return indice
                
                for indice in cartas_jugables:
                    carta = self.mano[indice]
                    if isinstance(carta, NaipeDeAccion) and carta.accion in [Accion.TOMA_DOS, Accion.TOMA_CUATRO]:
                        return indice
###### CLASE ROBOT ######

###### CLASE JUEGO ######
class Juego:
    def __init__(self):
        self.__mazoJuego = Mazo()
        self.__pozoJuego = Mazo()
        self.__jugadoresJuego: list[Jugador] = [Jugador("A"), Robot("B", "agresiva"), Jugador("C"), Robot("D", "conservadora")]
        self.__accionAcumulada = {"Tipo": None, "cantidad": 0}
        self.__sentidoJuego = 1
        self.__indiceJugadorActual = 0
        self.__ganadorJuego = None
        self.__cartaPozo = None 
    
    @property
    def mazoJuego(self):
        return self.__mazoJuego
    
    @property
    def pozoJuego(self):
        return self.__pozoJuego
    
    @property
    def jugadoresJuego(self):
        return self.__jugadoresJuego

    @property
    def accionAcumulada(self):
        return self.__accionAcumulada
    
    @property
    def sentidoJuego(self):
        return self.__sentidoJuego
    
    @property
    def indiceJugadorActual(self):
        return self.__indiceJugadorActual
    
    @property
    def ganadorJuego(self):
        return self.__ganadorJuego
    
    @property
    def cartaPozo(self):
        return self.__cartaPozo

    def arrancar(self):
        self.__mazoJuego.generarCartas()
        self.__mazoJuego.mezclar()
        #Reparto de cartas
        for _ in range(5):
            for jugador in self.__jugadoresJuego:
                carta = self.__mazoJuego.tomarCarta()
                jugador.recibirCarta(carta)
        #Obtener carta para iniciar le pozo
        cartaInicial = self.__mazoJuego.tomarCarta()
        while isinstance(cartaInicial, NaipeDeAccion):
            self.__mazoJuego.insertarCarta(0, cartaInicial)
            cartaInicial = self.__mazoJuego.tomarCarta()
        self.__pozoJuego.agregarCarta(cartaInicial)
        self.__cartaPozo = self.__pozoJuego.obtenerCartaPozo()
        self.cicloJuego()

    def verificacionMazo(self):
        if self.__mazoJuego.estaVacio():
            print("El mazo esta vacio. Se procedera a juntar y mezclar el pozo.")
            self.__mazoJuego.reemplazarCartas(self.__pozoJuego.cartas)
            self.__pozoJuego.reemplazarCartas([]) 
            self.__mazoJuego.mezclar()
            cartaInicial = self.__mazoJuego.tomarCarta()
            while isinstance(cartaInicial, NaipeDeAccion):
                self.__mazoJuego.insertarCarta(0, cartaInicial)
                cartaInicial = self.__mazoJuego.tomarCarta()
            self.__pozoJuego.agregarCarta(cartaInicial)
            print("Mazo listo. Pozo nuevo iniciado.")
            self.__accionAcumulada = {"tipo": None, "cantidad": 0}
    
    def siguienteJugador(self):
        # Avanza al siguiente jugador según el sentido del juego
        self.__indiceJugadorActual = (self.__indiceJugadorActual + self.__sentidoJuego) % len(self.__jugadoresJuego)

    def aplicarEfectoCarta(self, carta: Naipe):
        #Aplica las acciones saltar y reversa y acumula los toma dos y cuatro
        if isinstance(carta, NaipeDeAccion):
            if carta.accion == Accion.REVERSA:
                self.__sentidoJuego *= -1
                print("¡REVERSA! El sentido del juego cambió.")
            elif carta.accion == Accion.SALTA:
                print("¡SALTA! El siguiente jugador pierde su turno.")
                self.siguienteJugador()
            elif carta.accion == Accion.TOMA_DOS:
                self.__accionAcumulada["tipo"] = Accion.TOMA_DOS
                self.__accionAcumulada["cantidad"] += 1
                print(f"¡TOMA DOS! Acumulado: {self.__accionAcumulada['cantidad']} total de cartas a tomar:     {self.__accionAcumulada['cantidad'] * 2})")
            elif carta.accion == Accion.TOMA_CUATRO:
                self.__accionAcumulada["tipo"] = Accion.TOMA_CUATRO
                self.__accionAcumulada["cantidad"] += 1
                print(f"¡TOMA CUATRO! Acumulado: {self.__accionAcumulada['cantidad']} total de cartas a tomar:  {self.__accionAcumulada['cantidad'] * 4})")
    
    def jugarCarta(self, jugador: Jugador, indice: int) -> bool:
        #Procesar jugada y aplicar penalizacion de ADNA
        carta_jugada = jugador.descartarseDe(indice)
        if carta_jugada:
            self.__pozoJuego.agregarCarta(carta_jugada)
            print(f"{jugador.nombre} jugó: {carta_jugada.mostrarCarta()}")
            self.aplicarEfectoCarta(carta_jugada)
            time.sleep(3)
        
        if jugador.cantidadCartas() == 0:
            if not jugador.dijoAdna:
                print(f"{jugador.nombre} NO DIJO ADNÁ. PENALIZACIÓN: Agarra 2 cartas.")
                time.sleep(3)
                for _ in range(2):
                    self.verificacionMazo()
                    carta_pen = self.__mazoJuego.tomarCarta()
                    if carta_pen:
                        jugador.recibirCarta(carta_pen)
                print(f"{jugador.nombre} ahora tiene {jugador.cantidadCartas()} cartas y continúa jugando.")
                time.sleep(3)
                return False # No ganó
            self.__ganadorJuego = jugador
            print(f"{jugador.nombre} GANÓ LA PARTIDA")
            return True
        if jugador.cantidadCartas() > 1:
            jugador.dijoAdna = False
        return False

    def tomarCartasAcumuladas(self, jugador: Jugador):
        #Aplica la acción acumulada (Toma 2 o Toma 4)
        cantidad_tomar = self.__accionAcumulada["cantidad"]
        if self.__accionAcumulada["tipo"] == Accion.TOMA_DOS:
            cantidad_tomar *= 2
        elif self.__accionAcumulada["tipo"] == Accion.TOMA_CUATRO:
            cantidad_tomar *= 4
        print(f"{jugador.nombre} debe tomar {cantidad_tomar} cartas debido a la acción acumulada.")
        for _ in range(cantidad_tomar):
            self.verificacionMazo()
            carta = self.__mazoJuego.tomarCarta()
            if carta:
                jugador.recibirCarta(carta)
        # Resetear acción acumulada
        self.__accionAcumulada = {"tipo": None, "cantidad": 0}

    def obtenerContextoJuego(self, jugadorActual: Jugador) -> dict:
        #Recopila la información global del juego para las decisiones del Robot.
        conteo_oponentes = {}
        for otro_jugador in self.__jugadoresJuego:
            if otro_jugador is not jugadorActual:
                conteo_oponentes[otro_jugador.nombre] = otro_jugador.cantidadCartas()
        contexto = {
            "mazo_restante": self.__mazoJuego.cantidadCartas(),
            "conteo_oponentes": conteo_oponentes,
            "sentido_juego": self.__sentidoJuego,
        }
        return contexto

    def estadoPartida(self):
        print("#"*60)
        time.sleep(2)
        print("Estado de los jugadores:")
        for jugador in self.__jugadoresJuego:
            if isinstance(jugador, Robot):
                print(f"{jugador.nombre} (Robot): tiene {jugador.cantidadCartas()} cartas")
            else:
                print(f"{jugador.nombre} (Humano): tiene {jugador.cantidadCartas()} cartas")
        time.sleep(3)

        print("Estado del juego:")
        cartaPozo = self.__pozoJuego.obtenerCartaPozo()
        if cartaPozo:
            print(f"Carta en la cima del pozo: {cartaPozo.mostrarCarta()}")

        print(f"Cartas restantes del mazo: {len(self.__mazoJuego.cartas)}")
        time.sleep(3)

    def turno(self, jugador: Jugador) -> bool:
    # Retorna True si la partida termina.
        self.estadoPartida()
        self.__cartaPozo = self.__pozoJuego.obtenerCartaPozo()
        print("#"*60)
        print(f"Turno de {jugador.nombre}")
        if not isinstance(jugador, Robot):
            jugador.mostrarMano()
        if isinstance(jugador, Robot):
            jugador.cantarAdna() # El robot canta ADNÁ si tiene 1 carta
        contexto = self.obtenerContextoJuego(jugador)
        indice_elegido = jugador.elegirCarta(self.__cartaPozo, self.__accionAcumulada, contexto)
        # Procesar la decisión
        if indice_elegido is None or indice_elegido == -1:
            # Opción 'p' (humano) o Robot sin jugadas
            if self.__accionAcumulada["cantidad"] == 0:
                # Si no hay acción acumulada, roba 1 carta y pasa el turno
                self.verificacionMazo()
                carta_robada = self.__mazoJuego.tomarCarta()
                if carta_robada:
                    jugador.recibirCarta(carta_robada)
                    print(f"{jugador.nombre} tomó una carta del mazo. Turno finalizado.")
                return False
            else:
                self.tomarCartasAcumuladas(jugador)
                return False
        elif indice_elegido >= 0:
            self.jugarCarta(jugador, indice_elegido)

    
    def cicloJuego(self):
        #Bucle principal del juego.
        print("#"*60)
        print("¡El juego ha comenzado!")
        while self.__ganadorJuego is None:
            jugador = self.__jugadoresJuego[self.__indiceJugadorActual]
            self.turno(jugador)
            self.siguienteJugador()
        print(f"¡FIN DEL JUEGO! {self.__ganadorJuego.nombre} ha ganado.")


###### CLASE JUEGO ######

###### MAIN ######
juego = Juego()
juego.arrancar()