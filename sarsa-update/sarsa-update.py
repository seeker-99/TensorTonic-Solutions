def sarsa_update(q_table: list, state: int, action: int, reward: float, next_state: int, next_action: int, alpha: float, gamma: float) -> list:
    """
    Returns a copied Q-table after one SARSA update.
    """
    # Write code here
    # s = 0, a=1, r=1, s' = 1, a' = 0
    
    # q = [row[:] for row in q_table]   # copy, so the input isn't changed
    # delta = reward + gamma * (q[next_state][next_action]) - q[state][action]
    # q[state][action] = q[state][action] + alpha * delta 

    q = np.array(q_table, dtype=float)  
    q[state, action] += alpha * (reward + gamma * q[next_state, next_action] - q[state, action])
    return q.tolist()
    
    return q