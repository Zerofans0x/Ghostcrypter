use rand::Rng;

pub fn generate_random_bytes(_len: usize) -> Vec<u8> {
    rand::thread_rng().gen::<[u8; 32]>().to_vec()
}

pub fn generate_iv() -> [u8; 16] {
    rand::thread_rng().gen()
}
