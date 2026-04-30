import express from 'express';
import type { Application } from 'express';
import router from './routes.js';
import morgan from 'morgan';
import verifyDomain from './utils/verifyDomain.js';
import verifyApiKey from './utils/verifyApiKey.js';
import verifyRateLimit from './utils/rateLimit.js';
import path from 'path';

const app: Application = express();
app.disable('x-powered-by');
app.set('trust proxy', 1); // Indica a Express que confíe en el proxy de Vercel, para verficar la ip en rateLimit
app.use(verifyRateLimit);

app.use(express.json());
app.use("/uploads", express.static(path.resolve("uploads")));
app.use(morgan(':method :url :status :response-time ms'));

app.use(verifyDomain);
app.use(verifyApiKey);

app.use(router);

export default app;