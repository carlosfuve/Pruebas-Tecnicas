import 'dotenv/config';
import cors from 'cors';

const corsOptions = {
    origin: function (origin: string | undefined, callback: (err: Error | null, allow?: boolean) => void) {
        if (process.env.NODE_ENV === 'development') {
            console.log('[CORS] Entorno development - origen permitido:', origin);
            callback(null, true);
        } else {
            const allowedDomain = (process.env.DOMAIN ?? "").replace(/\/$/, "");
            console.log('[CORS] Entorno producción');
            console.log('[CORS] Origin recibido:', origin);
            console.log('[CORS] Dominio permitido (env):', allowedDomain);

            if (!origin || origin === allowedDomain) {
                console.log('[CORS] ✅ Origen permitido');
                callback(null, true);
            } else {
                console.log('[CORS] ❌ Origen bloqueado:', origin);
                callback(null, false);
            }
        }
    },
    methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
    allowedHeaders: ['Content-Type', 'Authorization', 'x-api-key'],
};

const verifyDomain = cors(corsOptions);

export default verifyDomain;