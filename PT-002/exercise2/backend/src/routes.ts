import { Router } from 'express';
import type { Request, Response } from 'express';
import nearest10 from './utils/places.js';

const router = Router();

router.use("/places", async (req: Request, res: Response) => {
    const [lat, long] = req.query.ll?.toString().split(',').map(Number) ?? [0, 0];
    const places = await nearest10(lat, long);
    return res.json({ places });
});

router.use('/', (_: Request, res: Response) => { return res.status(404).json({ message: 'Not found.' }) })

export default router;