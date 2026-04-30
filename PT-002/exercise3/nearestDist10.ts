

function ecludianDist(point1: [number, number], point2: [number, number]): number {
    const [x1, y1] = point1;
    const [x2, y2] = point2;
    return Math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2);
}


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
    const placesWithDistances = data.results.map((place: { name: string, latitude: number, longitude: number }) => {
        const distance = ecludianDist([latitude, longitude], [place.latitude, place.longitude]);
        return { distance, name: place.name }
    });
    return placesWithDistances.sort((a: { distance: number, name: string }, b: { distance: number, name: string }) => a.distance - b.distance);
}


nearest10(41.39624268234478, 2.15016040959).then(console.log).catch(console.error);