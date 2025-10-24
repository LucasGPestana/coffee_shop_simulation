import simpy


import random
from typing import Generator


from src.attendants import Attendants
from src.customer import Customer
from src.params.mm1_params import MM1Params
from src.params.mmm_params import MMmParams

class CoffeeShop:

    """Representa um cenário de simulação de uma cafeteria"""

    def __init__(self, avg_arrival_time: float, avg_service_time: float, attendants_amount: int) -> None:

        """Inicializa um objeto CoffeeShop com os parâmetros iniciais

        Parameters
        ----------
        avg_arrival_time: float
            Tempo médio de chegada dos clientes

        avg_service_time: float
            Tempo médio de atendimento dos clientes
        
        attendants_amount: int
            Quantidade de atendentes (servidores) da cafeteria
        
        """

        random.seed(42)

        self.env = simpy.Environment()
        self.avg_arrival_time = avg_arrival_time
        self.avg_service_time = avg_service_time
        self.attendants = Attendants(self.env, attendants_amount)
        self.log = {}

        if attendants_amount == 1:

            self.params = MM1Params(avg_arrival_time, avg_service_time)
        
        else:

            self.params = MMmParams(avg_arrival_time, avg_service_time, attendants_amount)

        self.env.process(self.build_scenario())
    
    def build_scenario(self) -> Generator[simpy.events.Process, None, None]:

        """Constrói um cenário de simulação da cafeteria, conforme os paramêtros definidos no construtor.

        Returns
        -------
        Generator[simpy.events.Process, None, None]
            Gerador que produz processos de clientes, aguardando a conclusão do evento 
            de pedido antes de criar o próximo cliente.
            
        """

        while True:

            customer = Customer(self.env, self.avg_arrival_time, self.avg_service_time)

            yield self.env.process(customer.order(self.attendants, self))

    def simulate(self, time: int) -> None:

        """Simula o cenário construído da cafeteria, em um determinado intervalo de tempo

        Parameters
        ----------
        time: int
            Intervalo de tempo da simulação, em minutos

        """

        self.env.run(until=time)

        