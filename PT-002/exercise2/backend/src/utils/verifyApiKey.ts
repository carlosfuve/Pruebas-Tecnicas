import 'dotenv/config'
import { Request, Response, NextFunction } from "express";

export default function verifyApiKey(req: Request, res: Response, next: NextFunction) {
    console.log('[API KEY] Middleware ejecutado');
    console.log('[API KEY] NODE_ENV:', process.env.NODE_ENV);

    if (process.env.NODE_ENV === 'development') {
        console.log('[API KEY] ✅ Entorno development - saltando verificación');
        next();
        return;
    }

    try {
        const apiKey: string | undefined = req.header('x-api-key');
        console.log('[API KEY] Header x-api-key recibido:', apiKey ? '***' + apiKey.slice(-4) : 'undefined');
        console.log('[API KEY] API_KEY configurada en env:', process.env.API_KEY ? '***' + process.env.API_KEY.slice(-4) : 'undefined');

        if (apiKey != undefined && apiKey === process.env.API_KEY) {
            console.log('[API KEY] ✅ API key válida');
            next();
        } else {
            console.log('[API KEY] ❌ API key inválida o ausente - devolviendo 401');
            const code: number = 401;
            res.status(code).json({ message: 'No estas autorizado para realizar peticiones' });
        }
    } catch (err) {
        console.error('[API KEY] Error inesperado:', err);
        const code: number = 401;
        res.status(code).json({ message: 'No estas autorizado para realizar peticiones' });
    }
}