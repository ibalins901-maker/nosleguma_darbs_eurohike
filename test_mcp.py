import asyncio
from fastmcp import Client


async def main():
    async with Client("https://nosleguma-darbs-eurohike-1.onrender.com/mcp") as client:

        # Pārbauda pieejamos MCP rīkus
        tools = await client.list_tools()

        print("Pieejamie MCP rīki:")

        for tool in tools:
            print(tool.name)

        # Pirmais tests
        print("\n1. Pārgājienu takas Polijā:")
        result = await client.call_tool(
            "find_locations",
            {"country": "Polija", "location_type": "trail"}
        )
        print(result.data)

        # Otrais tests
        print("\n2. Informācija par Sant Jeroni (Montserrat):")
        result = await client.call_tool(
            "get_location_details",
            {"name": "Sant Jeroni (Montserrat)"}
        )
        print(result.data)

        # Trešais tests
        print("\n3. Trīs augstākās virsotnes:")
        result = await client.call_tool(
            "highest_peaks",
            {"limit": 3}
        )
        print(result.data)

        # Ceturtais tests
        print("\n4. Neeksistējošs objekts:")
        result = await client.call_tool(
            "get_location_details",
            {"name": "Everest"}
        )
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())