// @ts-check

import { genAdditionSet } from './utils.js';

export class FropsAoModel {
    /**
     * @param {number} [w1=0]
     * @param {number} [w2=0]
     * @param {number} [b=0]
     */
    constructor(w1 = 0, w2 = 0, b = 0) {
        this.w1 = w1;
        this.w2 = w2;
        this.b = b;
    }

    /**
     * @param {number} x
     * @param {number} y
     */
    predict(x, y) {
        return this.w1 * x + this.w2 * y + this.b;
    }
}

export class FropsTrainer {
    /** @type {number} */
    learn_rate;
    /** @type {number} */
    epochs;
    /** @type {number} */
    inputlen;
    /** @type {number} */
    testlen;
    /** @type {number} */
    inputmax;
    /** @type {number} */
    testmax;
    /** @type {number[][]} */
    inputs;
    /** @type {number[][]} */
    tests;
    /** @type {FropsAoModel}*/
    model;
    /**
     * @param {number} [learn_rate=0.0001]
     */
    constructor(learn_rate = 0.0001) {
        this.learn_rate = learn_rate;
        /** @type {number} */
        this.epochs = 1000;
        /** @type {number} */
        this.inputlen = 1000;
        /** @type {number} */
        this.testlen = 1000;
        /** @type {number} */
        this.inputmax = 99;
        /** @type {number} */
        this.testmax = 99;
        /** @type {number[][]} */
        this.inputs = [];
        /** @type {number[][]} */
        this.tests = [];

        /** @type {FropsAoModel}*/
        this.model = new FropsAoModel(
            Math.random(),
            Math.random(),
            Math.random()
        );
    }
    /**
     * @param {number} [learn_rate=0.0001]
     */
    reset(learn_rate = 0.0001) {
        this.learn_rate = learn_rate;
        /** @type {number} */
        this.epochs = 1000;
        /** @type {number} */
        this.inputlen = 1000;
        /** @type {number} */
        this.testlen = 1000;
        /** @type {number} */
        this.inputmax = 99;
        /** @type {number} */
        this.testmax = 99;
        /** @type {number[][]} */
        this.inputs = [];
        /** @type {number[][]} */
        this.tests = [];

        /** @type {FropsAoModel}*/
        this.model = new FropsAoModel(
            Math.random(),
            Math.random(),
            Math.random()
        );
    }

    genDatas() {
        this.inputs = [];
        this.tests = [];
        for (let i = 0; i < this.inputlen; i++) {
            this.inputs.push(genAdditionSet(this.inputmax));
        }

        for (let i = 0; i < this.testlen; i++) {
            this.tests.push(genAdditionSet(this.testmax));
        }
    }

    /**
     * @param {number} a
     * @param {number} b
     * @param {number} c
     * @returns {number[]}
     */
    trainSingle(a, b, c) {
        const predicted = this.model.predict(a, b);
        const correct = c;

        const error = predicted - correct;
        const loss = error ** 2;
        const gradient_w1 = 2 * error * a;
        const gradient_w2 = 2 * error * b;
        const gradient_b = 2 * error;

        return [gradient_w1, gradient_w2, gradient_b, loss];
    }

    /**
     * @returns {number}
     */
    trainEpoch() {
        let loss = 0.0;
        let dw1 = 0.0;
        let dw2 = 0.0;
        let db = 0.0;

        for (const [a, b, c] of this.inputs) {
            let [tw1, tw2, tb, tls] = this.trainSingle(a, b, c);
            loss += tls;
            dw1 += tw1;
            dw2 += tw2;
            db += tb;
        }
        const n = this.inputs.length;
        dw1 /= n;
        dw2 /= n;
        db /= n;

        this.model.w1 -= this.learn_rate * dw1;
        this.model.w2 -= this.learn_rate * dw2;
        this.model.b -= this.learn_rate * db;

        return loss / n;
    }

    train() {
        for (let i = 0; i < this.epochs; i++) {
            const avgloss = this.trainEpoch();
            console.log(`Epoch ${i} | Loss: ${avgloss}`);
        }
    }

    /**
     * @returns {number}
     */
    test() {
        var loss = 0.0;
        for (const [a, b, c] of this.tests) {
            const predicted = this.model.predict(a, b);
            const curloss = (predicted - c) ** 2;
            console.log(
                `${a} + ${b} = ${predicted} | Correct: ${a + b} | Loss: ${curloss}`
            );
            loss += curloss;
        }
        return loss / this.tests.length;
    }
}
