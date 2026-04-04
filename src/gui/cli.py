import time


def CLIStart(storage, ssh):
    while True:
        print("\n Willkommen zum SSH CLI Terminal")
        print("-------------------------------")
        print("Wähle aus:")
        print("1. Liste aller Server 📋")
        print("2. Neuen Server hinzufügen ➕")
        print("3. Server editieren 🛠️")
        print("4. Connect ⛓️‍💥")
        print("5. Exit")
        print("------------------------------- \n")

        choice = input("Wahl: ")

        if choice == "1":
            storage.list_servers()

        elif choice == "2":
            storage.add_server(
                name=input("Name: "),
                host=input("Host: "),
                port=int(input("Port: ") or 22),
                username=input("Username: "),
                password=input("Password: ")
            )

        elif choice == "3":
            data = storage.load()
            for server in data:
                print(server.id, "▶", server.host, "-", server.username)
            print("-------------------------------")
            edit_choice = input("Auswahl: ")

            editServer = storage.get_server_by_id(int(edit_choice))
            if editServer is None:
                print("Server nicht gefunden")
                continue

            name     = input("Neuer Name (Enter = überspringen): ")
            host     = input("Neuer Host (Enter = überspringen): ")
            port     = input("Neuer Port (Enter = überspringen): ")
            username = input("Neuer Username (Enter = überspringen): ")
            password = input("Neues Password (Enter = überspringen): ")

            storage.edit_server(
                id=editServer.id,
                name=name or editServer.name,
                host=host or editServer.host,
                port=int(port or editServer.port),
                username=username or editServer.username,
                password=password or editServer.password
            )

        elif choice == "4":
            while True:
                data = storage.load()

                print("\n Wähle den Server aus:")
                for server in data:
                    print(server.id, "▶", server.host)
                print(" q for exit")
                print("-------------------------------\n")

                choice_id = input("Auswahl: ")

                if choice_id == "q":
                    break
                elif not choice_id.isdigit():
                    print("Bitte eine gültige Zahl eingeben")
                    continue

                server = storage.get_server_by_id(int(choice_id))
                if server is None:
                    print("Server nicht gefunden")
                    continue

                msg = ssh.connect(
                    host=server.host,
                    port=server.port,
                    username=server.username,
                    password=server.password
                )
                print("\n", msg)

                # === Chat Schleife ===
                while True:
                    command = input("ssh: ")

                    if command.lower() == "exit":
                        ssh.disconnect()
                        break

                    ssh.send(command)
                    time.sleep(1)

                    lines = ssh.terminal.get_screen()
                    output = "\n".join(line.rstrip() for line in lines if line.strip())

                    if output:
                        print(output)
                    else:
                        print("Keine Ausgabe")

        elif choice == "5":
            print("Bye 👋")
            break

        else:
            print("Ungültige Wahl")