import 'dotenv/config';
import app from './app.js';

const BACKEND_PORT: number = parseInt(process.env.PORT ?? "2525", 10);


app.listen(BACKEND_PORT, async () => {
    console.log(`HTTP Server listening on port: ${BACKEND_PORT}`);
});
