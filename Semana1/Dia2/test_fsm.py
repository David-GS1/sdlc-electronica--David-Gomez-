from fsm_demo import TrafficLightState, TrafficLightFSM

def test_EstadoPrincipal():
    fsm = TrafficLightFSM()
    assert fsm.state == TrafficLightState.RED

def test_transicion():
    fsm = TrafficLightFSM()
    fsm.transition()
    assert fsm.state == TrafficLightState.GREEN

def test_ciclo_completo():
    fsm = TrafficLightFSM()
    fsm.transition()
    fsm.transition()
    fsm.transition()
    assert fsm.state == TrafficLightState.RED


def test_conteo():
    fsm = TrafficLightFSM()
    fsm.transition()
    fsm.transition()
    fsm.transition()
    assert fsm._cycle_count == 3