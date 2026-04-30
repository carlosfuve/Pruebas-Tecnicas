import rateLimit from "express-rate-limit";

const verifyRateLimit = rateLimit({
    windowMs: 10 * 60 * 1000, // 10 min
    limit: 100,
    message: { error: "Demasiadas peticiones, por favor intentalo más tarde" },
    //max: 1000, // Máx 100 requests por IP
    standardHeaders: 'draft-8', // Devuelve los headers RateLimit
    legacyHeaders: false, // Desactiva los headers X-RateLimit
});

export default verifyRateLimit;