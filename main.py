import streamlit as st
import plotly.express as px
import pandas as pd


from src.coffee_shop import CoffeeShop


# Dados de sessão
if "scenarios" not in st.session_state:
    st.session_state.scenarios = {}

if "scenario_count" not in st.session_state:
    st.session_state.scenario_count = 1

if "scenarios_order" not in st.session_state:

    st.session_state.scenarios_order = []


def render_scenario(scenario_id: int):

    """Renderiza os widgets de cada cenário

    Parameters
    ----------
    scenario_id: int
        Identificador do cenário

    """

    with st.container():

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input(
                "Nome do cenário",
                f"Cenário {scenario_id}",
                key=f"name_{scenario_id}"
            )
            attendants = st.number_input(
                "Número de atendentes",
                min_value=1,
                value=1,
                key=f"attendants_{scenario_id}"
            )

        with col2:

            arrival = st.number_input(
                "Tempo médio de chegada",
                min_value=1.0,
                value=1.0,
                key=f"arrival_{scenario_id}"
            )

            service = st.number_input(
                "Tempo médio de atendimento",
                min_value=1.0,
                value=1.0,
                key=f"service_{scenario_id}"
            )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Adicionar ao gráfico", key=f"add_graphic_{scenario_id}"):
                
                
                    shop = CoffeeShop(arrival, service, attendants)
                    shop.simulate(480)
                    st.session_state.scenarios[name] = shop

                    if name not in st.session_state.scenarios_order:

                        st.session_state.scenarios_order.append(name)

        with col2:

            if st.button("Adicionar novo cenário", key=f"new_{scenario_id}"):

                st.session_state.scenario_count += 1
                st.rerun()  # força o Streamlit a redesenhar tudo

        st.divider()
        
# Renderiza os blocos de cenário dinamicamente
for i in range(1, st.session_state.scenario_count + 1):

    render_scenario(i)

with st.container(horizontal_alignment="center"):

    if st.button("Remover último cenário"):
    
        if st.session_state.scenario_count != 1:

            name = st.session_state.scenarios_order.pop()
        
            del st.session_state.scenarios[name]

            st.session_state.scenario_count -= 1

            st.rerun()


# Exibe resultados
if st.session_state.scenarios:

    df_data = []

    for name, shop in st.session_state.scenarios.items():

        for time, queue_length in shop.log.items():

            df_data.append([name, time, queue_length])

    df = pd.DataFrame(df_data, columns=["Cenário", "Tempo", "Tamanho da Fila"])

    fig = px.line(df, x="Tempo", y="Tamanho da Fila", color="Cenário")
    st.plotly_chart(fig)

    st.header(st.session_state.scenarios_order[0])

    shop = st.session_state.scenarios[
        st.session_state.scenarios_order[0]
    ]

    st.metric("Intensidade de tráfego", round(shop.params.traffic_intensity, 2))
    st.metric("Número médio de clientes no sistema", round(shop.params.avg_system_customer_number, 2))
    st.metric("Número médio de clientes na fila", round(shop.params.avg_line_customer_number, 2))
    st.metric("Tempo médio no sistema", round(shop.params.avg_system_time, 2))
    st.metric("Tempo médio de espera na fila", round(shop.params.avg_waiting_time, 2))

    st.divider()

    for i in range(1, len(st.session_state.scenarios_order)):

        previous_shop = st.session_state.scenarios[
            st.session_state.scenarios_order[i - 1]
        ]

        current_shop = st.session_state.scenarios[
            st.session_state.scenarios_order[i]
        ]

        current_shop_name = st.session_state.scenarios_order[i]

        traffic_intensity_reduction_percentage = (current_shop.params.traffic_intensity - previous_shop.params.traffic_intensity) / current_shop.params.traffic_intensity

        st.header(current_shop_name)

        st.metric("Intensidade de tráfego", round(current_shop.params.traffic_intensity, 2), f"{traffic_intensity_reduction_percentage:.0%}", delta_color="inverse")
        st.metric("Número médio de clientes no sistema", round(current_shop.params.avg_system_customer_number, 2))
        st.metric("Número médio de clientes na fila", round(current_shop.params.avg_line_customer_number, 2))
        st.metric("Tempo médio no sistema", round(current_shop.params.avg_system_time, 2))
        st.metric("Tempo médio de espera na fila", round(current_shop.params.avg_waiting_time, 2))

        st.divider()
