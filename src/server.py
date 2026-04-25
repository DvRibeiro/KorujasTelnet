import asyncio
import telnetlib3
from config.logger import setup_logging
from config.logger import get_logger

setup_logging()

logger = get_logger(__name__)


async def shell(reader, writer):
    logger.info('New connection from %s', writer.get_extra_info('peername'))

    writer.write('\r\nWelcome to the KorujasTelnet server!\r\n')

    writer.write('\r\nLogin:')
    inp = await reader.readline()

    if inp:
        writer.echo(inp)
        writer.write('\r\nLogged as: %s\r\n' % inp.strip())

        await writer.drain()

    writer.close()

async def main():
    server = await telnetlib3.create_server(port=5656, shell=shell)
    logger.info('Telnet server running on port 5656')
    await server.wait_closed()

asyncio.run(main())