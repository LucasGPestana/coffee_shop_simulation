class ModelParams:

    """Wrapper de paramêtros de um modelo genérico"""

    def __init__(self, avg_arrival_time: float, avg_service_time: float) -> None:

        """Inicializa um objeto do tipo ModelParams

        Parameters
        ----------
        avg_arrival_time: float
            Tempo médio de chegada dos clientes

        avg_service_time: float
            Tempo médio de atendimento dos clientes

        """

        self.avg_arrival_time = avg_arrival_time
        self.avg_service_time = avg_service_time

    @property
    def arrival_rate(self) -> float:

        """Taxa de chegada de clientes por unidade de tempo"""

        pass

    @property
    def service_rate(self) -> float:

        """Taxa de atendimento de clientes por unidade de tempo"""

        pass
    @property
    def traffic_intensity(self) -> float:

        """Intensidade de tráfego"""

        pass

    @property
    def avg_system_customer_number(self) -> float:

        """Número médio de clientes no sistema"""

        pass

    @property
    def avg_line_customer_number(self) -> float:

        """Número médio de clientes na fila"""

        pass
    
    @property
    def avg_system_time(self) -> float:

        """Tempo médio de clientes no sistema"""

        pass
    
    @property
    def avg_waiting_time(self) -> float:

        """Tempo médio de espera na fila"""

        pass