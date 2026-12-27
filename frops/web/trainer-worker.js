// @ts-check

import { FropsTrainer } from './model.js';

const trainer = new FropsTrainer();
let running = false;
let initd = false;

/**
 * @param {any} data
 */
function initTrainer(data) {
    if (initd) return;
    trainer.epochs = data.epochs ?? 1000;
    trainer.inputlen = data.inputlen ?? 1000;
    trainer.genDatas();
    initd = true;
    console.log('FropsTrainer : Init Done');
}

function trainEpoch() {
    if (trainer.epochs <= 0) return false;
    const loss = trainer.trainEpoch();

    self.postMessage({
        type: 'epoch',
        epoch: trainer.epochs,
        loss: loss,
        weights: {
            w1: trainer.model.w1,
            w2: trainer.model.w2,
            b: trainer.model.b,
        },
    });

    trainer.epochs--;
    return trainer.epochs > 0;
}

/**
 * @param {number} x
 * @param {number} y
 * @returns {number}
 */
function predict(x, y) {
    return trainer.model.predict(x, y);
}

self.onmessage = (event) => {
    if (event.data.type === 'init') {
        initTrainer(event.data);
        self.postMessage({
            type: 'init_reply',
            epochs: trainer.epochs,
            inputlen: trainer.inputlen,
            weights: {
                w1: trainer.model.w1,
                w2: trainer.model.w2,
                b: trainer.model.b,
            },
        });
    }

    if (event.data.type === 'reset') {
        running = false;
        initd = false;
        trainer.reset();
    }

    if (event.data.type === 'start') {
        if (running) return;

        running = true;
        const train = () => {
            if (!running) return;
            const hasLeft = trainEpoch();

            if (!hasLeft) {
                running = false;
                self.postMessage({ type: 'done' });
                return;
            }

            setTimeout(train, 0);
        };

        train();
    }

    if (event.data.type === 'stop') {
        running = false;
    }

    if (event.data.type === 'step') {
        if (!running) {
            const hasLeft = trainEpoch();

            if (!hasLeft) {
                self.postMessage({ type: 'done' });
            }
        }
    }

    if (event.data.type === 'predict') {
        if (!initd) {
            self.postMessage({
                type: 'predict_fail',
                msg: 'Model Not Initd',
            });
        }

        const predicted = predict(event.data.x, event.data.y);
        self.postMessage({
            type: 'predict_result',
            result: predicted,
        });
    }

    if (event.data.type === 'stop') {
        running = false;
    }
};
