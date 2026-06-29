%clear all

fname = 'noisyconversation.wav';
%fid =fopen(fname,'r');

[x,fs] = audioread(fname);
figure(1),spectrogram(x,100),title('Spectrogram of Noisy Audio');

k = linspace(-fs/2,fs/2,length(x));
X = fft(x);
X = X./max(X);
figure(2),plot(k,abs(fftshift(X))),title('DFT of Noisy Audio');
figure(3),plot(k,20*log10(abs(fftshift(X)))),title('log DFT of Noisy Audio');

[N,Wc]=buttord(0.38, 0.42, 1, 25);
[B,A]=butter(N,Wc);

% [H,W] = freqz(B,A,(length(x)-1)/2);
[H,W] = freqz(B,A,length(x)/2);
figure(4),plot(W/pi,abs(H)),title('Magnitude of Filter Response');

W = W.';
H = H.';
k2 = (fs/2)*[-fliplr(W) 0 W]/pi;
H2 = [fliplr(H) 1 H];

y = filter(B,A,x);
Y = fft(y);
Y = Y./max(Y);

figure(5),subplot(2,1,1),plot(k,abs(fftshift(X))),title('DFT Before Filtering'),hold on;
figure(5),subplot(2,1,1),plot(k2,abs(H2)),hold off;
figure(5),subplot(2,1,2),plot(k,abs(fftshift(Y))),title('DFT After Filtering'),hold on;
figure(5),subplot(2,1,2),plot(k2,abs(H2)),hold off;

figure(6),subplot(2,1,1),plot(x),title('Audio Before Filtering'),hold on;
figure(6),subplot(2,1,2),plot(y),title('Audio After Filtering');

figure(7),plot(k2,abs(H2));

l = filter(lowPASS,A,x);
L = fft(l);
L = L./max(L);

figure(8),subplot(2,1,1),plot(x),title('Audio Before Highpass Filtering'),hold on;
figure(8),subplot(2,1,2),plot(l),title('Audio After Highpass Filtering');

filename = 'filteredAudio.wav';
audiowrite(filename,l,fs);