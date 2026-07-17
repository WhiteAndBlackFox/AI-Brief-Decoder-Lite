import { ApiError } from '@/lib/api/api-error';
import { API_BASE_URL, EXTENSION_API_KEY } from '@/lib/api/config';

export async function fetchJson<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, {
      ...init,
      headers: {
        'Content-Type': 'application/json',
        'X-Extension-Api-Key': EXTENSION_API_KEY,
        ...init?.headers,
      },
    });
  } catch {
    throw new ApiError('Could not reach the backend. Is it running?');
  }

  if (!response.ok) {
    throw new ApiError(`Request failed with status ${response.status}`);
  }

  return (await response.json()) as T;
}
