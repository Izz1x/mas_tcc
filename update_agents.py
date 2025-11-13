#!/usr/bin/env python3
"""
Script para atualizar todos os agentes com confirmação de prontidão
"""

import os
import re

agents = [
    'produtor_milho.asl',
    'trader_1.asl',
    'trader_2.asl',
    'trader_3.asl', 
    'trader_4.asl',
    'consumidor_industria_1.asl',
    'consumidor_industria_2.asl',
    'consumidor_industria_3.asl',
    'porto_santos.asl',
    'porto_paranagua.asl',
    'porto_rio_grande.asl',
    'coordenador_simulacao.asl'
]

agent_names = {
    'produtor_milho.asl': 'produtor_milho',
    'trader_1.asl': 'trader_1',
    'trader_2.asl': 'trader_2',
    'trader_3.asl': 'trader_3',
    'trader_4.asl': 'trader_4',
    'consumidor_industria_1.asl': 'consumidor_industria_1',
    'consumidor_industria_2.asl': 'consumidor_industria_2', 
    'consumidor_industria_3.asl': 'consumidor_industria_3',
    'porto_santos.asl': 'porto_santos',
    'porto_paranagua.asl': 'porto_paranagua',
    'porto_rio_grande.asl': 'porto_rio_grande',
    'coordenador_simulacao.asl': 'coordenador_simulacao'
}

for agent_file in agents:
    file_path = os.path.join('src', 'agt', agent_file)
    agent_name = agent_names[agent_file]

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # 1. Ensure belief is !start. (revert if changed to start.)
    if 'start.\r\n' in content and '!start.\r\n' not in content:
        content = content.replace('start.\r\n', '!start.\r\n')
        print(f"Restored !start. belief in: {agent_file}")

    # 2. Ensure plan is +!start: true <- (revert if changed to start: true <-)
    # This regex ensures we only change 'start:' to '+!start:' if it's currently 'start:'
    content = re.sub(r'^(\s*)start: true <-', r'\1+!start: true <-', content, flags=re.MULTILINE)
    print(f"Restored +!start: true <- plan in: {agent_file}")

    # 3. Add .send(coordenador_simulacao, achieve, agent_ready) to the start plan
    if agent_name != 'coordenador_simulacao':
        send_line = f'    .send(coordenador_simulacao, achieve, agent_ready({agent_name}));\r\n'
        # Check if the line already exists to prevent duplicates
        if send_line.strip() not in content:
            # Find the line with .print("AgentName iniciado"); inside the +!start plan
            pattern_for_insertion = re.compile(
                r'^(?P<indent>\s*\+!start: true <-\r\n(?:\s*.+\r\n)*?)' + # Match plan head and any preceding lines
                r'(?P<print_line>\s*\.print\(\".*? iniciado\"\);\r\n)'
                , re.MULTILINE
            )

            def insert_send(match):
                # Insert the send_line after the print_line
                return match.group('print_line') + send_line

            content = pattern_for_insertion.sub(insert_send, content)
            print(f"Inserted .send(agent_ready) in: {agent_file}")
        else:
            print(f".send(agent_ready) already present in: {agent_file}")

    # Only write if content has changed
    if content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"File {agent_file} was modified.")
    else:
        print(f"No changes made to {agent_file}.")

    print(f"Finished processing for: {agent_file}\n")

print("Update of all agents completed!")
