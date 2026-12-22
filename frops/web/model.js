// @ts-check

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
		return this.w1 * x + this.w2 * y + this.b
	}
}

export class FropsTrainer{
	/**
		* @param {number} [learn_rate=0.0001] 
	*/
	constructor(learn_rate = 0.0001){
		this.learn_rate = learn_rate
	}

}
