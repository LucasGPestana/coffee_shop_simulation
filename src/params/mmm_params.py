from src.utils.factorial import factorial 
from src.params.model_params import ModelParams

class MMmParams(ModelParams):

    """
    Wrapper com os parâmetros do modelo MMm, conforme a notação de Kendall
    
    1° M - Tempos de chegada dos clientes assumem uma distribição exponencial.
    2° M - Tempos de atendimento dos clientes assumem uma distribição exponencial.
    m - Número de servidores
    """

    def __init__(self, avg_arrival_time: float, avg_service_time: float, m: int):

        """Inicializa um objeto MMmParams

        Parameters
        ----------
        avg_arrival_time: float
            Tempo médio de chegada dos clientes

        avg_service_time: float
            Tempo médio de atendimento dos clientes
        
        m: int
            Número de servidores disponíveis

        """

        super().__init__(avg_arrival_time, avg_service_time)
        self.m = m

    @property
    def arrival_rate(self) -> float:

        """Taxa de chegada de clientes por unidade de tempo"""

        return 1 / self.avg_arrival_time

    @property
    def service_rate(self) -> float:

        """Taxa de atendimento de clientes por unidade de tempo"""

        return 1 / self.avg_service_time

    @property
    def traffic_intensity(self) -> float:

        return self.arrival_rate / (self.m * self.service_rate)

    @property
    def zero_customer_system_probability(self) -> float:

        """Probabilidade do sistema ter zero clientes"""

        if self.traffic_intensity == 1:

            return 0.0

        return (
            1 + ((self.m * self.traffic_intensity) ** self.m) / (factorial(self.m) * (1 - self.traffic_intensity)) +
            sum([((self.m * self.traffic_intensity) ** n) / factorial(n) for n in range(1, self.m)])
        ) ** -1
    
    @property
    def m_or_more_queue_customer_probability(self) -> float:

        """Probabilidade de haver m ou mais clientes no sistema"""

        if self.traffic_intensity == 1:

            return 0.0

        return (((self.m * self.traffic_intensity) ** self.m) / (factorial(self.m) * (1 - self.traffic_intensity))) * self.zero_customer_system_probability

    @property
    def avg_system_customer_number(self) -> float:

        """Número médio de clientes no sistema"""

        if self.traffic_intensity == 1:

            return 0.0

        return self.m * self.traffic_intensity + (self.traffic_intensity * self.m_or_more_queue_customer_probability) / (1 - self.traffic_intensity)

    @property
    def avg_line_customer_number(self) -> float:

        """Número médio de clientes na fila"""

        if self.traffic_intensity == 1:

            return 0.0

        return (self.traffic_intensity * self.m_or_more_queue_customer_probability) / (1 - self.traffic_intensity)
    
    @property
    def avg_system_time(self) -> float:

        """Tempo médio de clientes no sistema"""

        if self.traffic_intensity == 1:

            return 0.0

        return (1 / self.service_rate) * (1 + self.m_or_more_queue_customer_probability / (self.m * (1 - self.traffic_intensity)))

    @property
    def avg_waiting_time(self) -> float:

        """Tempo médio de espera na fila"""

        if self.traffic_intensity == 1:

            return 0.0

        return self.m_or_more_queue_customer_probability / (self.m * self.service_rate * (1 - self.traffic_intensity))