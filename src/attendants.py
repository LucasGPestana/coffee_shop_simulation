import simpy


from typing import Generator, Union

class Attendants:

    """Representa os atendentes da cafeteria"""

    def __init__(self, env: simpy.Environment, attendants_amount: int) -> None:

        """Inicializa um objeto Attendants

        Parameters
        ----------
        env: simpy.Environment
            Objeto de ambiente do simpy para simulação
        
        attendants_amout: int
            Quantidade de atendentes da cafeteria
        """

        self.env = env
        self.resource = simpy.Resource(env, capacity=attendants_amount)
    
    def serve(self, service_time: float, coffee_shop_obj: 'CoffeeShop') -> Generator[Union[simpy.resources.resource.Request, simpy.events.Timeout, simpy.resources.resource.Release], None, None]:

        """Processo de servir o cliente, após um pedido.

        Parameters
        ----------
        service_time: float
            Tempo de atendimento do cliente pelos atendentes
        
        coffee_shop_obj: CoffeeShop
            Objeto CoffeeShop para coleta de dados
        
        Returns
        -------
        Generator[Union[simpy.resources.resource.Request, simpy.events.Timeout, simpy.resources.resource.Release], None, None]
            Gerador que produz uma solicitação de recurso, um intervalo de tempo de serviço e a liberação de um recurso.
        """

        coffee_shop_obj.log[self.env.now] = len(self.resource.queue)

        request = self.resource.request()

        yield request
        #print("Atendimento começo:", self.env.now)

        coffee_shop_obj.log[self.env.now] = len(self.resource.queue)
        

        yield self.env.timeout(service_time)
        
        #print("Atendimento fim:", self.env.now)

        coffee_shop_obj.log[self.env.now] = len(self.resource.queue)

        yield self.resource.release(request)

        coffee_shop_obj.log[self.env.now] = len(self.resource.queue)


    