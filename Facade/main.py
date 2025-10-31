from __future__ import annotations


class Facade:
    """
    Proporciona una interfaz simplificada para interactuar con los subsistemas.
    """

    def __init__(self, subsystem1=None, subsystem2=None):
        self._subsystem1 = subsystem1 or Subsystem1()
        self._subsystem2 = subsystem2 or Subsystem2()

    def operation(self):
        """
        Coordina las operaciones de los subsistemas.
        """
        return "\n".join([
            "Inicializando subsistemas:",
            self._subsystem1.operation1(),
            self._subsystem2.operation1(),
            "Ejecutando acciones:",
            self._subsystem1.operation_n(),
            self._subsystem2.operation_z()
        ])


class Subsystem1:
    """
    Representa el primer subsistema.
    """

    def operation1(self):
        return "Subsystem1: Listo!"

    def operation_n(self):
        return "Subsystem1: Ejecutando!"


class Subsystem2:
    """
    Representa el segundo subsistema.
    """

    def operation1(self):
        return "Subsystem2: Preparado!"

    def operation_z(self):
        return "Subsystem2: Disparando!"


def client_code(facade):
    """
    Código del cliente que usa la interfaz simplificada del Facade.
    """
    print(facade.operation())


if __name__ == "__main__":
    # Crear subsistemas y pasarlos al Facade
    facade = Facade(Subsystem1(), Subsystem2())
    client_code(facade)