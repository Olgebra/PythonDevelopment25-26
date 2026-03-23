import os
import asyncio
from cowsay import list_cows, read_dot_cow, cowsay as cowsay_


def get_cowfile(cow_name):
    if cow_name is not None and len(cow_name.split(os.sep)) > 1:
        with open(cow_name, "r") as f:
            return read_dot_cow(f)


def cowsay(cow_name, msg):
    cow = cowsay_(
        message=msg,
        cow=cow_name or "default",
        cowfile=get_cowfile(cow_name),
    )
    return cow


available_cows = list_cows()
clients = {}
client_cows = {}


def parse_cmd(q):
    line = q.result().decode().strip()
    cmd = line.split()
    if len(cmd) == 0:
        raise RuntimeError(f"No command")
    elif cmd[0] in ("who", "cows", "quit"):
        if len(cmd) != 1:
            raise RuntimeError(f"Unexpected argument: {cmd[1]}")
    elif cmd[0] == "login":
        if len(cmd) == 1:
            raise RuntimeError(f"An argument was expected")
        elif len(cmd) != 2:
            raise RuntimeError(f"Unexpected argument: {cmd[2]}")
    elif cmd[0] == "yield":
        if len(cmd) == 1:
            raise RuntimeError(f"An argument was expected")
        cmd = line.split(maxsplit=1)
    elif cmd[0] == "say":
        if len(cmd) < 3:
            raise RuntimeError(f"Two arguments was expected")
        cmd = line.split(maxsplit=2)
    else:
        raise RuntimeError(f"Unknown command: {cmd[0]}")
    return cmd


async def chat(reader, writer):
    me = "{}:{}".format(*writer.get_extra_info("peername"))
    print(me)
    clients[me] = asyncio.Queue()
    send = asyncio.create_task(reader.readline())
    receive = asyncio.create_task(clients[me].get())
    while not reader.at_eof():
        done, pending = await asyncio.wait([send, receive], return_when=asyncio.FIRST_COMPLETED)
        for q in done:
            if q is send:
                try:
                    cmd = parse_cmd(q)
                except Exception as e:
                    print(e)
                    cmd = None

                send = asyncio.create_task(reader.readline())
                if cmd is None:
                    pass
                elif cmd[0] == "quit":
                    if me in client_cows:
                        available_cows.append(client_cows[me])
                        client_cows.pop(me)
                    send.cancel()
                    receive.cancel()
                    writer.write("You are logged out.\n".encode())
                elif cmd[0] == "who":
                    cows = "\n".join(f"{client}: {cow}" for client, cow in client_cows.items())
                    writer.write(f"{cows}\n".encode())
                elif cmd[0] == "cows":
                    cows = ", ".join(available_cows)
                    writer.write(f"{cows}\n".encode())
                elif cmd[0] == "login":
                    cow_name = cmd[1]
                    if me in client_cows:
                        writer.write("You are already logged in.\n".encode())
                    elif cow_name not in list_cows():
                        writer.write("Unknown cow name.\n".encode())
                    elif cow_name not in available_cows:
                        writer.write("The cow is already in use.\n".encode())
                    else:
                        client_cows[me] = cow_name
                        available_cows.remove(cow_name)
                        writer.write("You are logged in.\n".encode())
                elif cmd[0] == "yield":
                    if me not in client_cows:
                        writer.write("You are not logged in.\n".encode())
                    else:
                        for out in clients.values():
                            if out is not clients[me]:
                                await out.put(cowsay(client_cows[me], cmd[1]))
                elif cmd[0] == "say":
                    if me not in client_cows:
                        writer.write("You are not logged in.\n".encode())
                    elif cmd[1] not in client_cows.values():
                        writer.write("There is no such user.\n".encode())
                    else:
                        receiver = [idx for idx, cow in client_cows.items() if cow == cmd[1]][0]
                        out = clients[receiver]
                        if out is not clients[me]:
                            await out.put(cowsay(client_cows[me], cmd[2]))
            elif q is receive:
                receive = asyncio.create_task(clients[me].get())
                writer.write(f"{q.result()}\n".encode())
                await writer.drain()
    send.cancel()
    receive.cancel()
    print(me, "DONE")
    del clients[me]
    writer.close()
    await writer.wait_closed()


async def main():
    server = await asyncio.start_server(chat, "0.0.0.0", 1337)
    async with server:
        await server.serve_forever()


asyncio.run(main())