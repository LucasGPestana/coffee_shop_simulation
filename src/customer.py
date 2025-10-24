import random
import simpy


from typing import Generator


from src.attendants import Attendants


class Customer:

    """Representa um cliente da cafeteria"""

    def __init__(self, env: simpy.Environment, avg_arrival_time: float, avg_service_time: float) -> None:

        """Inicializa um objeto Customer

        Parameters
        ----------
        env: simpy.Environment
            Objeto de ambiente do simpy para simulação
        
        avg_arrival_time: float
            Tempo médio de chegada dos clientes

        avg_service_time: float
            Tempo médio de atendimento dos clientes

        attendants_amout: int
            Quantidade de atendentes da cafeteria

        """

        self.env = env
        self.arrival_time = random.expovariate(1 / avg_arrival_time) # Gera um tempo de chegada aleatório a partir de uma distribuição exponencial
        self.service_time = random.expovariate(1 / avg_service_time) # Gera um tempo de atendimento aleatório a partir de uma distribuição exponencial

    def order(self, attendants: Attendants, coffee_shop_obj: 'CoffeeShop') -> Generator[simpy.events.Timeout, None, None]:

        """Processo de pedir algo na cafeteria. As etapas desse processo são:

        1) Chegar ao estabelecimento
        2) Esperar até que o atendente fique disponível
        3) Ser atendido pelo atendente

        As etapas 2 e 3 ocorrem em attendants.serve

        Parameters
        ----------
        attendants: Attendants
            Os atendentes da cafeteria
        
        coffee_shop_obj: CoffeeShop
            Objeto CoffeeShop para coleta de dados
        
        Returns
        -------
        Generator[simpy.events.Timeout, None, None]
            Gerador que produz intervalos de chegada dos clientes

        """
        
        coffee_shop_obj.log[self.env.now] = len(attendants.resource.queue)

        # 1. Simular chegada do cliente
        yield self.env.timeout(self.arrival_time)
        #print("Chegada do cliente:", self.env.now)

        coffee_shop_obj.log[self.env.now] = len(attendants.resource.queue)

        self.env.process(attendants.serve(self.service_time, coffee_shop_obj))