
async function nearest10(latitude: number, longitude: number): Promise<{ name: string }[]> {
    const API_KEY = process.env.FOURSQUARE_API_KEY as string || "";

    const res = await fetch(
        `https://places-api.foursquare.com/places/search?ll=${latitude}%2C${longitude}`,
        {
            headers: {
                authorization: `Bearer ${API_KEY}`,
                'X-Places-Api-Version': '2025-06-17',
                accept: 'application/json',
            },
        }
    );
    if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
    const data = await res.json();
    return data.results.map((place: { name: string }) => ({ name: place.name }));
}


nearest10(41.39624268234478, 2.15016040959).then(console.log).catch(console.error);