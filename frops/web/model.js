// @ts-check

import {genAdditionSet} from './utils.js';

export class FropsAoModel{
	/**
		* @param {number} [w1=0] 
		* @param {number} [w2=0] 
		* @param {number} [b=0] 
	*/
	constructor(w1 = 0, w2 = 0, b = 0){
		this.w1 = w1;
		this.w2 = w2;
		this.b = b;
	}

	/**
		* @param {number} x 
		* @param {number} y 
	*/
	predict(x, y){
		return this.w1 * x + this.w2 * y + this.b;
	}
}

export class FropsTrainer{
	/**
		* @param {number} [learn_rate=0.0001] 
	*/
	constructor(learn_rate = 0.0001){
		this.learn_rate = learn_rate;
		/** @type {number} */
		this.epoch = 1000;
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
		this.model = new FropsAoModel(Math.random(), Math.random(), Math.random());


	}


	genDatas(){
		for(let i = 0; i < this.inputlen; i++){
			this.inputs.push(genAdditionSet(this.inputmax));
		}
		
		for(let i = 0; i < this.testlen; i++){
			this.tests.push(genAdditionSet(this.testmax));
		}
	}

	/**
		* @param {number} a 
		* @param {number} b
		* @param {number} c 
		* @returns {number}
	*/
	trainSingle(a, b, c){
		const predicted = this.model.predict(a, b);
		const correct = c;

		const loss = (predicted - correct) ** 2;
        const gradient_w1 = 2 * (predicted - correct) * a;
        const gradient_w2 = 2 * (predicted - correct) * b;
        const gradient_b = 2 * (predicted - correct);

		this.model.w1 -= this.learn_rate * gradient_w1;
		this.model.w2 -= this.learn_rate * gradient_w2;
		this.model.b -= this.learn_rate * gradient_b;

		return loss;
	}

	/**
		* @returns {number}
	*/
	trainEpoch(){
		var loss = 0.0;

		for (const [a, b, c] of this.inputs){
			loss += this.trainSingle(a, b, c);
		}

		return loss / this.inputs.length;
	}

	train(){
		for (let i = 0; i < this.epoch; i++){
			const avgloss = this.trainEpoch();
			console.log(`Epoch ${i} | Loss: ${avgloss}`);
		}
	}

	

}
