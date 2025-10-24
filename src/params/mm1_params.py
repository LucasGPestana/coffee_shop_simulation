from src.params.model_params import ModelParams

class MM1Params(ModelParams):

    """
    Wrapper com os parâmetros do modelo MM1, conforme a notação de Kendall
    
    1° M - Tempos de chegada dos clientes assumem uma distribição exponencial.
    2° M - Tempos de atendimento dos clientes assumem uma distribição exponencial.
    1 - Número de servidores
    """

    def __init__(self, avg_arrival_time: float, avg_service_time: float) -> None:

        """Inicializa um objeto MM1Params

        Parameters
        ----------
        avg_arrival_time: float
            Tempo médio de chegada dos clientes

        avg_service_time: float
            Tempo médio de atendimento dos clientes

        """

        super().__init__(avg_arrival_time, avg_service_time)

    @property
    def arrival_rate(self) -> float:

        """Taxa de chegada de clientes por unidade de tempo"""

        return 1 / self.avg_arrival_time

    @property
    def service_rate(self):

        """Taxa de atendimento de clientes por unidade de tempo"""

        return 1 / self.avg_service_time

    @property
    def traffic_intensity(self):

        """Intensidade de tráfego"""

        return self.arrival_rate / self.service_rate

    @property
    def avg_system_customer_number(self):

        """Número médio de clientes no sistema"""

        if self.traffic_intensity == 1:

            return 0.0

        return self.traffic_intensity / (1 - self.traffic_intensity)

    @property
    def avg_line_customer_number(self):

        """Número médio de clientes na fila"""

        if self.traffic_intensity == 1:

            return 0.0

        return (self.traffic_intensity ** 2) / (1 - self.traffic_intensity)
    
    @property
    def avg_system_time(self):

        """Tempo médio de clientes no sistema"""

        if self.traffic_intensity == 1:

            return 0.0

        return 1 / (self.service_rate * (1 - self.traffic_intensity))

    @property
    def avg_waiting_time(self):

        """Tempo médio de espera na fila"""

        if self.traffic_intensity == 1:

            return 0.0

        return self.traffic_intensity / (self.service_rate * (1 - self.traffic_intensity))